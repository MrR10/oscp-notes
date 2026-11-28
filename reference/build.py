# -*- coding: utf-8 -*-
"""
Generate command-arsenal.html (searchable) and command-arsenal.md (repo)
from data.py. Single source of truth -> both outputs, no drift.

    python3 build.py
"""
import json
import re
import datetime
import data

TITLE = "Command Arsenal"
SUBTITLE = "OSCP offensive technique reference — every command decoded"
INTRO = ("A searchable reference of the offensive techniques that recur across the "
         "OSCP / HTB box methodology, each decoded piece-by-piece. "
         "Legend: $IP = the target, 10.10.14.x / $LHOST = you (tun0).")
TODAY = datetime.date.today().isoformat()

T = data.TECHNIQUES
PHASES = data.PHASES


def github_slug(h):
    s = h.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s", "-", s)
    return s


# ===========================================================================
# MARKDOWN
# ===========================================================================
def md_code_inline(frag):
    return f"`` {frag} ``" if "`" in frag else f"`{frag}`"


def build_markdown():
    out = []
    out.append(f"# {TITLE}\n")
    out.append(f"> {SUBTITLE}\n")
    out.append(INTRO + "\n")
    out.append("**How to use:** jump to a phase below, or just `Ctrl-F` / use GitHub's "
               "file search for a keyword (`nmap`, `smb`, `kerberoast`, `suid` …) — every "
               "technique is tagged, so a search for a tool name surfaces each place it's used.\n")
    out.append(f"*{len(T)} techniques · generated {TODAY}*\n")

    out.append("## Contents\n")
    for p in PHASES:
        n = sum(1 for x in T if x["phase"] == p)
        if n:
            out.append(f"- [{p}](#{github_slug(p)}) ({n})")
    out.append("")

    for p in PHASES:
        items = [x for x in T if x["phase"] == p]
        if not items:
            continue
        out.append(f"\n## {p}\n")
        for x in items:
            out.append(f"### {x['title']}")
            out.append(f"`tags:` {', '.join(x['tags'])}\n")
            out.append("```bash")
            out.append(x["cmd"])
            out.append("```")
            if x["decode"]:
                out.append("")
                for frag, meaning in x["decode"]:
                    out.append(f"- {md_code_inline(frag)} — {meaning}")
            if x["why"]:
                out.append(f"\n**Why:** {x['why']}")
            if x["gotcha"]:
                out.append(f"\n**Gotcha:** {x['gotcha']}")
            out.append("")
    return "\n".join(out) + "\n"


# ===========================================================================
# HTML  (JS builds the DOM from DATA; nothing is HTML-interpolated by hand)
# ===========================================================================
def safe_json(obj):
    s = json.dumps(obj, ensure_ascii=False)
    # neutralise anything that could break out of the <script> or an HTML parser
    return s.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
  :root{
    --bg:#0b0f14; --panel:#11161d; --card:#151b24; --card2:#0f141b;
    --border:#242c38; --border2:#303a49;
    --text:#e6edf3; --muted:#8b98a9; --faint:#5d6b7d;
    --accent:#3ddc84; --accent2:#58a6ff; --warn:#e3b341; --code:#d6dee8;
    --chip:#1b2230; --chipborder:#2b3545;
    --radius:14px; --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
    --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  }
  *{box-sizing:border-box}
  html,body{margin:0;background:var(--bg);color:var(--text);font-family:var(--sans);
    -webkit-font-smoothing:antialiased;line-height:1.5}
  a{color:var(--accent2);text-decoration:none}
  .wrap{max-width:1040px;margin:0 auto;padding:0 20px 80px}

  header.hero{padding:34px 0 10px}
  .hero h1{margin:0;font-size:30px;letter-spacing:-.4px;display:flex;align-items:center;gap:12px}
  .hero h1 .dot{width:11px;height:11px;border-radius:50%;background:var(--accent);
    box-shadow:0 0 14px var(--accent)}
  .hero .sub{color:var(--muted);margin-top:8px;font-size:15px}
  .hero .intro{color:var(--faint);margin-top:10px;font-size:13.5px;max-width:760px}
  .hero .intro code{color:var(--accent);background:none;font-family:var(--mono)}

  .searchbar{position:sticky;top:0;z-index:20;background:linear-gradient(var(--bg),var(--bg) 70%,transparent);
    padding:14px 0 10px;margin-top:8px}
  .searchrow{display:flex;gap:10px;align-items:center}
  .searchinput{position:relative;flex:1}
  .searchinput svg{position:absolute;left:14px;top:50%;transform:translateY(-50%);opacity:.5}
  #q{width:100%;padding:13px 44px 13px 42px;font-size:15px;color:var(--text);
    background:var(--panel);border:1px solid var(--border2);border-radius:12px;outline:none;font-family:var(--mono)}
  #q:focus{border-color:var(--accent);box-shadow:0 0 0 3px rgba(61,220,132,.13)}
  .kbd{position:absolute;right:12px;top:50%;transform:translateY(-50%);color:var(--faint);
    border:1px solid var(--border2);border-radius:6px;padding:1px 7px;font-size:12px;font-family:var(--mono)}
  #count{color:var(--muted);font-size:13px;white-space:nowrap;min-width:94px;text-align:right}

  .chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
  .chip{cursor:pointer;user-select:none;font-size:12.5px;padding:6px 12px;border-radius:999px;
    background:var(--chip);border:1px solid var(--chipborder);color:var(--muted);transition:.12s}
  .chip:hover{border-color:var(--accent);color:var(--text)}
  .chip.active{background:var(--accent);color:#06240f;border-color:var(--accent);font-weight:600}

  section.phase{margin-top:30px}
  .phase > h2{font-size:15px;text-transform:uppercase;letter-spacing:1.2px;color:var(--accent);
    margin:0 0 14px;padding-bottom:9px;border-bottom:1px solid var(--border);display:flex;
    justify-content:space-between;align-items:baseline}
  .phase > h2 .n{color:var(--faint);font-size:12px;letter-spacing:.5px}

  .card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);
    padding:16px 18px;margin-bottom:14px}
  .card h3{margin:0 0 9px;font-size:17px;letter-spacing:-.2px}
  .tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}
  .tag{cursor:pointer;font-size:11.5px;color:var(--muted);background:var(--card2);
    border:1px solid var(--border);border-radius:6px;padding:2px 8px;font-family:var(--mono)}
  .tag:hover{color:var(--accent);border-color:var(--accent)}

  .cmdbox{position:relative;background:#0a0e13;border:1px solid var(--border);border-radius:10px;margin-bottom:12px}
  pre{margin:0;padding:14px 16px;overflow-x:auto;font-family:var(--mono);font-size:13.2px;
    color:var(--code);line-height:1.6}
  .copy{position:absolute;top:8px;right:8px;cursor:pointer;background:var(--chip);color:var(--muted);
    border:1px solid var(--chipborder);border-radius:7px;padding:4px 10px;font-size:12px;font-family:var(--mono)}
  .copy:hover{color:var(--text);border-color:var(--accent2)}
  .copy.ok{color:var(--accent);border-color:var(--accent)}

  .decode{display:grid;grid-template-columns:minmax(120px,auto) 1fr;gap:5px 16px;margin:4px 0 12px;font-size:13.4px}
  .decode .f{font-family:var(--mono);color:var(--accent2);white-space:nowrap}
  .decode .m{color:var(--muted)}
  .why{font-size:13.8px;color:#c6d2e0;border-left:3px solid var(--accent);padding:2px 0 2px 13px;margin:2px 0}
  .gotcha{font-size:13.2px;color:#d9c48a;border-left:3px solid var(--warn);padding:2px 0 2px 13px;margin:9px 0 2px}
  .gotcha b,.why b{color:inherit}

  .empty{display:none;color:var(--muted);text-align:center;padding:60px 0;font-size:15px}
  .empty code{color:var(--accent);font-family:var(--mono)}
  footer{margin-top:50px;color:var(--faint);font-size:12.5px;text-align:center;border-top:1px solid var(--border);padding-top:20px}
  @media(max-width:640px){
    .decode{grid-template-columns:1fr;gap:1px 0}
    .decode .f{margin-top:7px}
    #count{display:none}
  }
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <h1><span class="dot"></span>__TITLE__</h1>
    <div class="sub">__SUBTITLE__</div>
    <div class="intro">__INTRO__</div>
  </header>

  <div class="searchbar">
    <div class="searchrow">
      <div class="searchinput">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>
        <input id="q" type="text" autocomplete="off" spellcheck="false" placeholder="Search techniques, tools, flags…  (try: nmap, smb, kerberoast, suid)">
        <span class="kbd">/</span>
      </div>
      <div id="count"></div>
    </div>
    <div class="chips" id="chips"></div>
  </div>

  <main id="list"></main>
  <div class="empty" id="empty">No match. Try a tool name, a flag, or a phase — e.g. <code>pty</code>, <code>-sC</code>, <code>privesc</code>.</div>

  <footer>__TITLE__ · __N__ techniques · generated __TODAY__ · $IP = target · 10.10.14.x = you</footer>
</div>

<script>
const DATA = __DATA__;
const PHASES = __PHASES__;

const norm = s => (s||"").toLowerCase();
const list = document.getElementById('list');
const q = document.getElementById('q');
const countEl = document.getElementById('count');
const emptyEl = document.getElementById('empty');
const chipsEl = document.getElementById('chips');

let activePhase = null;
const cards = [];
const sections = {};

// --- phase filter chips ---
function makeChip(label, phase){
  const c = document.createElement('div');
  c.className = 'chip' + (phase===activePhase?' active':'');
  c.textContent = label;
  c.onclick = () => { activePhase = (activePhase===phase)?null:phase;
    [...chipsEl.children].forEach(ch=>ch.classList.toggle('active', ch._phase===activePhase));
    filter(); };
  c._phase = phase;
  return c;
}
{
  const all = makeChip('All', null); all.classList.toggle('active', activePhase===null); chipsEl.appendChild(all);
  PHASES.forEach(p => { if(DATA.some(x=>x.phase===p)) chipsEl.appendChild(makeChip(p, p)); });
}

// --- build cards ---
function el(tag, cls, txt){ const e=document.createElement(tag); if(cls)e.className=cls; if(txt!=null)e.textContent=txt; return e; }

PHASES.forEach(phase => {
  const items = DATA.filter(x => x.phase===phase);
  if(!items.length) return;
  const sec = el('section','phase');
  const h = el('h2'); h.appendChild(el('span',null,phase));
  const n = el('span','n', items.length+' techniques'); h.appendChild(n);
  sec.appendChild(h);

  items.forEach(x => {
    const card = el('div','card');
    card.appendChild(el('h3', null, x.title));

    if(x.tags && x.tags.length){
      const tags = el('div','tags');
      x.tags.forEach(tg => { const tEl=el('span','tag',tg);
        tEl.onclick=()=>{ q.value=tg; activePhase=null;
          [...chipsEl.children].forEach(ch=>ch.classList.toggle('active',ch._phase===null));
          filter(); q.focus(); };
        tags.appendChild(tEl); });
      card.appendChild(tags);
    }

    const box = el('div','cmdbox');
    const pre = el('pre'); pre.appendChild(el('code',null,x.cmd)); box.appendChild(pre);
    const btn = el('button','copy','copy');
    btn.onclick = () => { navigator.clipboard.writeText(x.cmd).then(()=>{
      btn.textContent='copied'; btn.classList.add('ok');
      setTimeout(()=>{btn.textContent='copy'; btn.classList.remove('ok');},1200);
    }).catch(()=>{ btn.textContent='select+copy'; }); };
    box.appendChild(btn);
    card.appendChild(box);

    if(x.decode && x.decode.length){
      const d = el('div','decode');
      x.decode.forEach(([f,m])=>{ d.appendChild(el('div','f',f)); d.appendChild(el('div','m',m)); });
      card.appendChild(d);
    }
    if(x.why){ const w=el('div','why'); w.appendChild(el('b',null,'Why: ')); w.appendChild(document.createTextNode(x.why)); card.appendChild(w); }
    if(x.gotcha){ const g=el('div','gotcha'); g.appendChild(el('b',null,'Gotcha: ')); g.appendChild(document.createTextNode(x.gotcha)); card.appendChild(g); }

    const hay = norm([x.title, x.phase, (x.tags||[]).join(' '), x.cmd,
      (x.decode||[]).map(p=>p[0]+' '+p[1]).join(' '), x.why, x.gotcha].join(' '));
    cards.push({card, phase, hay});
    sec.appendChild(card);
  });
  sections[phase] = sec;
  list.appendChild(sec);
});

// --- filter ---
function filter(){
  const terms = norm(q.value).split(/\s+/).filter(Boolean);
  let shown = 0;
  const perPhase = {};
  cards.forEach(c => {
    const okPhase = !activePhase || c.phase===activePhase;
    const okText = terms.every(tm => c.hay.includes(tm));
    const vis = okPhase && okText;
    c.card.style.display = vis?'':'none';
    if(vis){ shown++; perPhase[c.phase]=(perPhase[c.phase]||0)+1; }
  });
  PHASES.forEach(p => { if(sections[p]) sections[p].style.display = perPhase[p]?'':'none'; });
  countEl.textContent = shown + (shown===1?' result':' results');
  emptyEl.style.display = shown?'none':'block';
}

// --- keyboard ---
q.addEventListener('input', filter);
document.addEventListener('keydown', e => {
  if(e.key==='/' && document.activeElement!==q){ e.preventDefault(); q.focus(); q.select(); }
  else if(e.key==='Escape' && document.activeElement===q){ q.value=''; filter(); q.blur(); }
});
filter();
</script>
</body>
</html>
"""


def build_html():
    html = (HTML_TEMPLATE
            .replace("__DATA__", safe_json(T))
            .replace("__PHASES__", safe_json(PHASES))
            .replace("__TITLE__", TITLE)
            .replace("__SUBTITLE__", SUBTITLE)
            .replace("__INTRO__", INTRO.replace("$IP", "<code>$IP</code>")
                     .replace("10.10.14.x", "<code>10.10.14.x</code>")
                     .replace("$LHOST", "<code>$LHOST</code>"))
            .replace("__N__", str(len(T)))
            .replace("__TODAY__", TODAY))
    return html


if __name__ == "__main__":
    with open("command-arsenal.md", "w", encoding="utf-8") as f:
        f.write(build_markdown())
    with open("command-arsenal.html", "w", encoding="utf-8") as f:
        f.write(build_html())
    print("wrote command-arsenal.md and command-arsenal.html")
    print("techniques:", len(T))
