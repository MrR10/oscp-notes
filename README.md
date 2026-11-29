# OSCP / PEN-200 Notes

> A comprehensive, phase-based methodology and command reference for the **OffSec Certified Professional (OSCP+ / PEN-200)** exam — enumeration, exploitation, Linux & Windows privilege escalation, Active Directory, and pivoting.

[![Docs](https://img.shields.io/badge/docs-online-2ea44f?logo=readthedocs&logoColor=white)](https://mrr10.github.io/oscp-notes/) ![Exam](https://img.shields.io/badge/exam-OSCP%2B-red) ![Course](https://img.shields.io/badge/course-PEN--200-blue) ![License](https://img.shields.io/github/license/MrR10/oscp-notes?color=blue) ![Last commit](https://img.shields.io/github/last-commit/MrR10/oscp-notes)

> 📖 **Read these notes as a searchable site → [mrr10.github.io/oscp-notes](https://mrr10.github.io/oscp-notes/)** — instant search, dark mode, and the live Command Arsenal.

These notes are organised the way the exam is actually fought: **enumerate → find a foothold → escalate → pivot → repeat**, across standalone hosts and an Active Directory chain. Each page follows the same shape — *methodology → decision flow → the actual commands → gotchas.*

> ⚠️ **Study aid only.** The OSCP exam **prohibits LLMs and AI chatbots** (and mass scanners, auto-exploitation tools, and commercial tools). Use these notes for learning and lab practice — never during the exam itself.

---

## The exam at a glance

| | |
|---|---|
| **Hands-on window** | 23 hours 45 minutes, proctored |
| **Report window** | +24 hours to write & submit a professional report |
| **Targets** | 3 standalone machines + 1 Active Directory set (3 machines) = 6 hosts |
| **Standalone points** | 20 each (10 initial access + 10 privesc) → 60 total |
| **Active Directory points** | 40 total, split 10 / 10 / 20 across the chain (works in sequence) |
| **Max score** | 100 points; **no bonus points** (removed Nov 1, 2024) |
| **Passing** | 70/100 through Nov 30 2026; **equated scaled scoring** from Dec 1 2026 |
| **Proof** | Screenshot + `local.txt` (user) and `proof.txt` (root/SYSTEM) per host |

### Tool restrictions (read these twice)

- **Metasploit / Meterpreter:** usable on **one** machine of your choice only. Using `msfvenom` to generate shellcode, or using the `exploit/multi/handler`, does **not** count as "using Metasploit."
- **Banned:** spoofing (IP/ARP/DNS/NBNS); commercial tools (Metasploit Pro, Burp Pro, Cobalt Strike); automatic exploitation tools (`db_autopwn`, `browser_autopwn`, **SQLmap**, SQLninja); mass vulnerability scanners (Nessus, OpenVAS, Nexpose, **Nuclei**); and **AI chatbots / LLMs**.
- **Allowed:** single-target tools — Nikto, `gobuster`/`feroxbuster`/dirb, Hydra, BloodHound (Legacy/CE), and automated *enumeration* scripts (linPEAS/winPEAS) — **as long as they don't auto-exploit** (if a script lands a shell on its own, that's a banned auto-exploitation and the points are void).

---

## The master methodology

```mermaid
flowchart TD
  A["Target in scope"] --> B["Full port + service enumeration"]
  B --> C["Enumerate every service deeply"]
  C --> D{"Foothold vector?"}
  D -->|public exploit| E["Find / modify exploit"]
  D -->|web app| F["Web attacks"]
  D -->|weak creds| G["Password attacks"]
  E --> H["Initial shell (user)"]
  F --> H
  G --> H
  H --> I["Stabilise shell + local enum"]
  I --> J["Privilege escalation (Linux / Windows)"]
  J --> K["root / SYSTEM — grab proof.txt"]
  K --> L{"Credentials / AD in reach?"}
  L -->|yes| M["Pivot / tunnel -> next host -> repeat"]
  L -->|no| N["Next target"]
```

**Golden rule of OSCP: enumeration is 80% of the exam.** When you're stuck, you have not enumerated enough — go back a step, not forward.

> **Read [The OSCP mindset & method](methodology/enumeration-methodology.md) first.** It's the heart of this repo — how to *think* on an unknown box, how to read output, and the stuck-protocol for when you hit a wall. Every other page is detail underneath it.

---

## Contents

### Methodology
- [Exam strategy](methodology/exam-strategy.md) — format, points, time management, restrictions, note-taking, reporting
- [Enumeration methodology](methodology/enumeration-methodology.md) — the enumerate-first loop and mindset

### Quick reference
- [**Command Arsenal**](reference/command-arsenal.md) — every recurring technique, decoded flag-by-flag and searchable by keyword (`nmap`, `smb`, `kerberoast`, `suid`…). Open [`reference/command-arsenal.html`](reference/command-arsenal.html) for a live filter-as-you-type version; both are generated from a single source in [`reference/`](reference/README.md).

### Enumeration
- [Nmap & port scanning](enumeration/nmap-port-scanning.md)
- [Service enumeration (per-port playbook)](enumeration/service-enumeration.md)

### Exploitation
- [Finding & modifying exploits](exploitation/finding-and-modifying-exploits.md)
- [Shells & payloads](exploitation/shells-and-payloads.md)
- [File transfers](exploitation/file-transfers.md)
- [Metasploit (within exam limits)](exploitation/metasploit.md)

### Web
- [Web application attacks](web/web-attacks.md) — *(pairs with the deeper [BSCP web notes](https://github.com/MrR10/bscp-notes))*

### Password attacks
- [Password attacks & cracking](password-attacks/password-attacks.md)

### Privilege escalation
- [Linux privilege escalation](privilege-escalation/linux-privesc.md)
- [Windows privilege escalation](privilege-escalation/windows-privesc.md)

### Active Directory
- [AD enumeration](active-directory/ad-enumeration.md)
- [AD attacks (Kerberoast, AS-REP, spraying, ACLs)](active-directory/ad-attacks.md)
- [AD lateral movement & domain compromise](active-directory/ad-lateral-movement.md)

### Pivoting
- [Tunneling, port forwarding & pivoting](pivoting/tunneling-pivoting.md)

### References
- [**References & further reading**](references/external-resources.md) — authoritative external guides per topic: Linux/Windows privesc (g0tmi1k, GTFOBins, LOLBAS, PEASS-ng), Active Directory (The Hacker Recipes, ired.team, WADComs), pivoting, cracking, and exploit-dev.

### Extras
- [**Worked walkthrough — the mindset in motion**](walkthrough/example-box-walkthrough.md) — one fictional box from nmap to root, narrated to show *how* the method is used (read this after the mindset page)
- [Exam report template](reporting/report-template.md) — fill-as-you-go, built around OffSec's reproducibility bar
- [Kali setup script](scripts/setup.sh) — stages chisel, ligolo, PEAS, impacket, seclists, potatoes, etc. into `~/tools` and `~/www`

---

## How to use these notes

Work the [master methodology](#the-master-methodology) top to bottom per host. Start at [enumeration](enumeration/nmap-port-scanning.md), and when a service looks interesting jump to its section in the [per-port playbook](enumeration/service-enumeration.md). Got a shell? Go to the matching [privesc](privilege-escalation/linux-privesc.md) page. Found domain creds? Move to [Active Directory](active-directory/ad-enumeration.md). Need to reach an internal host? [Pivoting](pivoting/tunneling-pivoting.md).

Commands use these placeholders: `$IP` (target), `$LHOST` (your box), `$LPORT` (your listener), `$USER` / `$PASS` / `$DOMAIN`.

## References

📚 The full, categorised list lives in **[References & further reading](references/external-resources.md)** — general wikis, per-topic deep dives (Linux/Windows privesc, AD, pivoting), password cracking, and exploit-dev.

Quick picks: [HackTricks](https://book.hacktricks.wiki/) · [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) · [GTFOBins](https://gtfobins.github.io/) · [LOLBAS](https://lolbas-project.github.io/) · [g0tmi1k — Linux privesc](https://blog.g0tmi1k.com/2011/08/basic-linux-privilege-escalation/) · [The Hacker Recipes](https://www.thehacker.recipes/)

## Disclaimer

For authorised use only — OffSec lab machines, your own lab, and systems you have explicit written permission to test. Never use these techniques against systems you don't own or aren't contracted to assess.
