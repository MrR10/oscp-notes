# Exam strategy

[← Back to index](../README.md)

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

**Passing combinations** (through Nov 2026): full AD (40) + two standalone fully (40) = 80; or three standalone fully (60) + first AD host (10) = 70; etc. The AD 40 is the single biggest block — most people's plan centres on it.

## Tool restrictions

- **Metasploit/Meterpreter: one machine only.** Choose it deliberately (usually the standalone you can't crack manually). `msfvenom` for payloads and `multi/handler` are **always** fine and don't "spend" your MSF machine.
- **Banned:** spoofing; commercial tools (MSF Pro, Burp Pro, Cobalt Strike, Core Impact); **auto-exploitation** (`db_autopwn`, `browser_autopwn`, **SQLmap**, SQLninja); **mass scanners** (Nessus, OpenVAS, Nexpose, Nuclei); **AI chatbots / LLMs** (ChatGPT, Gemini, KAI, etc. — treated as third-party help).
- **Allowed single-target tools:** Nikto, gobuster/feroxbuster/dirb/dirsearch, Hydra, BloodHound (Legacy/CE), netexec/crackmapexec, and automated **enumeration** scripts — but an enum script that *auto-exploits* (lands a shell itself) voids the points.

## Time management (a workable plan)

| Window | Focus |
|---|---|
| 0:00–0:30 | Kick off `nmap` on **all** targets in parallel; set up your notes/dirs per host |
| 0:30–4:00 | Work the AD set foothold (it's 40 pts — get on the board early) |
| 4:00–10:00 | Push the AD chain as far as it goes; rotate to a standalone if hard-stuck |
| 10:00–18:00 | Standalone machines: one at a time, full enum → foothold → privesc |
| 18:00–21:00 | Finish the host you're closest on; re-enumerate the stuck ones |
| 21:00–23:45 | **Stop hacking early.** Verify every flag + screenshot is saved, re-take any missing proof |

- **The 20-minute rule:** if a step yields nothing new in ~20 min, switch targets. Stuck = under-enumerated.
- **Take breaks.** Eat, walk, sleep if it's a long exam. Fatigue loses more points than any missed exploit.
- **Screenshot as you go** — every flag, every `whoami`, the exploit command. Lose a screenshot = lose the points even if you rooted it.

## Note-taking & reporting

- Keep per-host notes from minute one: open ports, versions, creds found, every command that worked, and **where each flag came from**.
- Tools: Obsidian / CherryTree / Sublime — whatever you'll actually use under pressure. Structure: one note per host with sections Enumeration / Foothold / PrivEsc / Proof.
- **The report is graded.** It must let a reader **reproduce** each compromise: steps, commands, screenshots (flag + IP visible), and the proof hashes. A rooted box with an unreproducible writeup can be rejected.
- Save a report template beforehand (OffSec provides one). Fill it as you go, not at hour 23.

## Mindset

- Enumeration first, always. 80% of OSCP is noticing the thing you already enumerated.
- Keep a **checklist** per host so you never skip a port or a privesc vector under stress.
- "Try Harder" means *try differently* — re-read output, change one variable, revisit an earlier service with fresh eyes.
