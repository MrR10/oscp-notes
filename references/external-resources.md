# References & further reading

Curated external resources that go deeper than these notes. Everything here is
authoritative and actively maintained (links verified Nov 2026). When a technique
in these notes needs more depth, this is where to go next.

> **Exam reminder:** during the OSCP you may use static, single-target tooling and
> reference material, but **not** AI/LLMs or auto-exploitation tools. Use these to
> *learn* in the lab.

---

## 🧭 General / all-in-one

- **[HackTricks](https://book.hacktricks.wiki/)** — the single most useful offensive-security wiki; checklists for nearly every service, OS, and escalation path. Your first stop when stuck.
- **[PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings)** — payloads and bypass techniques for every web and post-exploitation category.
- **[ired.team](https://www.ired.team/)** — clear, technical red-team notes (especially Windows and AD internals).
- **[OffSec PEN-200 / OSCP course page](https://www.offsec.com/courses/pen-200/)** — the official syllabus, exam guide, and rules.
- **[TJnull's OSCP-like boxes list (NetSecFocus)](https://docs.google.com/spreadsheets/d/1dwSMIAPIam0PuRBkCiDI88pU3yzrqqHkDtBngUHNCw8/)** — the community-standard HTB/PG practice list.
- **[ippsec.rocks](https://ippsec.rocks/)** — searchable index of IppSec's HTB walkthrough videos; search a technique, jump to the minute he does it.

## 🔎 Enumeration

- **[Nmap reference guide](https://nmap.org/book/man.html)** — the authoritative flag-by-flag manual.
- **[feroxbuster](https://github.com/epi052/feroxbuster)** · **[ffuf](https://github.com/ffuf/ffuf)** — content/parameter discovery tools and their full option docs.
- **[SecLists](https://github.com/danielmiessler/SecLists)** — the wordlists every scan above depends on.

## 🌐 Web exploitation

- **[PortSwigger Web Security Academy](https://portswigger.net/web-security)** — the best free training for every web vulnerability class (also the backbone of the BSCP).
- **[OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/)** — a structured methodology for testing web apps.
- **[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)** — concise, correct how-tos per topic.

## 🐧 Linux privilege escalation

- **[g0tmi1k — Basic Linux Privilege Escalation](https://blog.g0tmi1k.com/2011/08/basic-linux-privilege-escalation/)** — the classic that every PEAS check still traces back to. Read it once end to end.
- **[GTFOBins](https://gtfobins.github.io/)** — "I can run X as root — now what?" The lookup table from a binary to a root shell.
- **[PEASS-ng — linPEAS](https://github.com/peass-ng/PEASS-ng)** — the automated enumeration script (and its Windows sibling).
- **[HackTricks — Linux Privilege Escalation](https://book.hacktricks.wiki/en/linux-hardening/privilege-escalation/index.html)** — the exhaustive checklist.
- **[Sushira/Linux-smart-enumeration](https://github.com/diego-treitos/linux-smart-enumeration)** — a quieter, tiered alternative to linPEAS.

## 🪟 Windows privilege escalation

- **[LOLBAS](https://lolbas-project.github.io/)** — living-off-the-land binaries; the Windows analogue of GTFOBins.
- **[PEASS-ng — winPEAS](https://github.com/peass-ng/PEASS-ng)** — automated Windows enumeration.
- **[FuzzySecurity — Windows Privilege Escalation Fundamentals](https://www.fuzzysecurity.com/tutorials/16.html)** — the canonical manual-method walkthrough.
- **[Absolomb — Windows Privilege Escalation Guide](https://www.absolomb.com/2018-01-26-Windows-Privilege-Escalation-Guide/)** — practical, example-driven.
- **[PayloadsAllTheThings — Windows Privesc](https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Methodology%20and%20Resources/Windows%20-%20Privilege%20Escalation.md)** — dense reference of every vector.

## 🏛️ Active Directory

- **[The Hacker Recipes](https://www.thehacker.recipes/)** — the best-structured AD attack reference anywhere; maps 1:1 to real tooling.
- **[ired.team — Active Directory](https://www.ired.team/offensive-security-experiments/active-directory-kerberos-abuse)** — deep dives on Kerberos, delegation, and ACL abuse.
- **[S1ckB0y1337 — AD Exploitation Cheat Sheet](https://github.com/S1ckB0y1337/Active-Directory-Exploitation-Cheat-Sheet)** — fast command reference for the full kill chain.
- **[WADComs](https://wadcoms.github.io/)** — interactive cheat sheet of Windows/AD offensive commands by context.
- **[Orange Cyberdefense — Pentesting AD mind maps](https://orange-cyberdefense.github.io/ocd-mindmaps/)** — the decision-tree posters of AD attack paths.
- **[BloodHound docs](https://bloodhound.specterops.io/)** — collection, Cypher queries, and edge abuse reference.

## 🔀 Pivoting & tunnelling

- **[ligolo-ng](https://github.com/nicocha30/ligolo-ng)** — the modern tun-based pivot (with usage docs in the README).
- **[chisel](https://github.com/jpillora/chisel)** — fast TCP/UDP tunnel over HTTP; the reverse-SOCKS workhorse.
- **[sshuttle](https://github.com/sshuttle/sshuttle)** — transparent "poor-man's VPN" over SSH.
- **[HackTricks — Tunnelling & Port Forwarding](https://book.hacktricks.wiki/en/generic-methodologies-and-resources/tunneling-and-port-forwarding.html)** — every method side by side.

## 🔑 Password attacks & cracking

- **[Hashcat example hashes](https://hashcat.net/wiki/doku.php?id=example_hashes)** — identify any hash and its `-m` mode.
- **[CrackStation](https://crackstation.net/)** — instant lookups for unsalted hashes.
- **[weakpass](https://weakpass.com/)** — large, ranked wordlists when rockyou isn't enough.

## 🐚 Shells, payloads & exploit dev

- **[revshells.com](https://www.revshells.com/)** — generate a reverse shell in any language, with the listener to match.
- **[HackTricks — Shells](https://book.hacktricks.wiki/en/generic-methodologies-and-resources/shells/linux.html)** — shell one-liners and stabilisation.
- **[Exploit-DB](https://www.exploit-db.com/)** — the database behind `searchsploit`.
- **[justinsteven — dostackbufferoverflowgood](https://github.com/justinsteven/dostackbufferoverflowgood)** — the friendliest intro to the PEN-200 stack buffer overflow.

---

*See also the in-repo [Command Arsenal](../reference/command-arsenal.md) for the decoded commands, and the [walkthrough](../walkthrough/example-box-walkthrough.md) for the method in motion.*
