# OSCP Exam Report Template

[← Back to index](../README.md)

Fill this in **as you go**, not at hour 23. The report is graded on **reproducibility** — a grader must be able to repeat every compromise from your writeup alone. A box you rooted but can't reproduce in the report scores **zero**. OffSec provides an official template too; use theirs for the final submission and this one as the working structure you fill live.

> **Rules of thumb:** every flag screenshot must show the flag **and** `ip a`/`ipconfig` in the same frame. Every step must include the exact command. Paste `local.txt`/`proof.txt` hashes as text. If a step needed a modified exploit, include the modified exploit (or the diff).

---

# OffSec OSCP Exam Report

**Candidate:** <name> · **OSID:** <OS-XXXXX> · **Exam date:** <date>

## 1. High-Level Summary

A short paragraph: how many machines were compromised, which, and the overall result. One or two sentences on the general weaknesses found (e.g. "credential reuse and missing patches").

**Machines compromised:**

| Host | IP | Initial access | Privesc | Points |
|---|---|---|---|---|
| Standalone 1 | | | | 20 |
| Standalone 2 | | | | 20 |
| Standalone 3 | | | | 20 |
| AD — MS01 | | | | 10 |
| AD — MS02 | | | | 10 |
| AD — DC01 | | | | 20 |

---

## 2. Standalone — <IP>

### 2.1 Enumeration
Open ports + services (paste the `nmap` summary). What you found and what stood out.
```text
<nmap output>
```

### 2.2 Initial Access
The vulnerability, the exact steps, the command(s). **Screenshot:** the moment of the shell + `id`/`whoami`.
```bash
<the exploit command / request>
```
> If you modified a public exploit, include the modification here.

**`local.txt`:**
```
<paste hash>
```
*(Screenshot: `local.txt` with `ip a`/`ipconfig` visible.)*

### 2.3 Privilege Escalation
How you went from user to root/SYSTEM — enumeration that revealed it, then the exact steps.
```bash
<privesc command>
```
**`proof.txt`:**
```
<paste hash>
```
*(Screenshot: `proof.txt` with `id`/`whoami` and `ip a`/`ipconfig` visible.)*

---

## 3. Active Directory Set

### 3.1 Initial Foothold — <MS01 / IP>
How you breached the first AD host (the breach-scenario cred or an exploit). Steps, commands, screenshot, `local.txt`/`proof.txt`.

### 3.2 Lateral Movement — <MS02 / IP>
The credential/hash/ticket you obtained from MS01 and how you used it to reach MS02. Steps, commands, proof.

### 3.3 Domain Compromise — <DC01 / IP>
The path to the DC (DCSync, a privileged credential, etc.). Steps, commands, `proof.txt` on the DC.

> **Keep a credentials table as you go** — it makes this section (and the exam) far easier:

| Credential | Source | Works on | Admin where |
|---|---|---|---|
| `user:pass` | | | |
| `user:NThash` | | | |

---

## 4. Appendix — Proof Contents

All `local.txt` / `proof.txt` hashes collected, one block per host, for quick grader verification.

```
Standalone1 local: <hash>
Standalone1 proof: <hash>
...
```

---

### Working-notes reminder (delete before submission)
```text
[ ] every host: screenshot of flag WITH ip/ipconfig in frame
[ ] every foothold + privesc: exact command pasted
[ ] modified exploits included
[ ] credentials table filled
[ ] enough detail that a stranger could reproduce each step
```
