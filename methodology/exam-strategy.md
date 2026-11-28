# Exam strategy

[← Back to index](../README.md) · Pair this with the [mindset page](enumeration-methodology.md) — strategy is how you *spend your 24 hours*; mindset is how you *think inside each box*.

## Format & scoring

| Item | Detail |
|---|---|
| Hands-on | 23h 45m, proctored (webcam + screen share) |
| Report | +24h after the hacking window |
| Targets | 3 standalone + 1 AD set (3 machines) |
| Standalone | 20 pts each = 60 (10 initial access + 10 privesc) |
| AD set | 40 pts, split 10 / 10 / 20, chained in sequence |
| Pass | 70/100 (through Nov 30 2026); scaled scoring from Dec 1 2026 |
| Proof | `local.txt` (user) + `proof.txt` (root/SYSTEM), with a screenshot showing the flag **and** `ip a` / `ipconfig` |

### Reading the point math (this shapes your whole plan)

The AD set is **40 points in one block** — nearly half a pass. It's also *sequential*: the three machines chain, and you can't realistically get the 20-point final host without the two before it. That has two consequences:

- **The AD set is the highest-leverage target**, so you start there — but it's also the one that can swallow hours. You need a cutoff.
- **The standalones are independent 20s** (10 for a shell, 10 for root). They're your insurance: three fully-owned standalones (60) + the first AD host (10) = 70 = pass, *without* finishing the AD chain. Knowing this removes the panic if the DC won't fall — you have another road to 70.

Think of it as: get the AD foothold early for points-on-the-board, push it as far as it flows, but never let it block you from the guaranteed points sitting in the standalones.

## Tool restrictions (and the reasoning)

- **Metasploit/Meterpreter: one machine only.** The restriction exists because OffSec wants to see you can exploit *manually*. Spend your one use deliberately — usually a standalone with a finicky public exploit you can't get stable by hand. **Don't** spend it on the AD set: one MSF session won't carry a three-host manual chain (you need repeatable PtH/tickets across hosts), so burning it there wastes it. `msfvenom` and `multi/handler` are always free and don't count.
- **Banned:** spoofing; commercial tools (MSF Pro, Burp Pro, Cobalt Strike); **auto-exploitation** (`db_autopwn`, `browser_autopwn`, **SQLmap**, SQLninja); **mass scanners** (Nessus, OpenVAS, Nexpose, Nuclei); **AI chatbots / LLMs**. The theme: anything that *finds or exploits for you* is banned, because the exam tests *your* judgment. Tools that just *enumerate* a single target are fine.
- **The trap:** an *enumeration* script (linPEAS, winPEAS) is allowed — but if it *auto-exploits* (lands a shell itself), that's banned auto-exploitation and voids the points. Use them to see, then exploit by hand.

## Time management — and why each rule exists

| Window | Focus |
|---|---|
| 0:00–0:30 | Kick off `nmap` on **all** targets in parallel; set up per-host notes/dirs |
| 0:30–4:00 | AD foothold — get on the board early (40 pts in play) |
| 4:00–10:00 | Push the AD chain; rotate to a standalone if hard-stuck |
| 10:00–18:00 | Standalones, one at a time: full enum → foothold → privesc |
| 18:00–21:00 | Finish whatever you're closest on; re-enumerate the stuck ones |
| 21:00–23:45 | **Stop hacking early** — verify every flag + screenshot is saved |

- **Scan everything first, in parallel.** nmap is slow and passive — there's no reason to do it serially. Start all scans at minute zero so enumeration data is ready while you work the first box.
- **Get a flag in the first few hours.** Not for the points alone — for your *head*. The exam has a panic spiral (nothing's working → stress → tunnel vision → more nothing). A single early flag breaks it and lets you think.
- **The 20-minute rule.** No *new information* in ~20 min → run the [stuck-protocol](enumeration-methodology.md#the-stuck-protocol-what-try-harder-really-means), then rotate. Staying on a stuck box past 20 minutes is almost always sunk-cost, not persistence.
- **Stop hacking at ~21:00, not 23:45.** The last ~3 hours are for *proof*, not exploits. A box you rooted but whose screenshot you forgot scores **zero**. Budget real time to verify every flag and `ip`/`whoami` screenshot is captured.
- **Breaks are strategy, not weakness.** Eat, walk, sleep if it's a long sitting. A tired brain misses the one output line that was the answer — fatigue loses more points than any exploit you didn't know.

## Note-taking & reporting (the graded part people neglect)

The report is **graded**, and a rooted box with an unreproducible writeup can be **rejected** — so note-taking isn't admin, it's points.

- **From minute one, per host:** open ports, versions, every credential found, every command that *worked*, and **exactly where each flag came from**. You will not remember at hour 20; write it down at hour 2.
- **Screenshot discipline:** every flag with `id`/`ipconfig` in frame, plus the exploit command. The grader must be able to *reproduce* each compromise from your report — steps, commands, screenshots, proof hashes.
- **Use a template** (OffSec provides one) and fill it *as you go*, section per host: Enumeration / Foothold / PrivEsc / Proof. Writing the report at hour 23 on no sleep is how people fail an exam they passed.
- Tools: whatever you'll actually use under pressure — Obsidian, CherryTree, Sublime. Decide before exam day, not during.

## Mindset in one line

Enumeration first, always; stuck means under-enumerated; try *differently*, not harder; and prove everything you pop. The [mindset page](enumeration-methodology.md) is the long version — read it twice.
