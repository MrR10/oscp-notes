# Enumeration methodology

[← Back to index](../README.md)

> **The one rule of OSCP:** when you are stuck, you have not enumerated enough. Go *back* a step, not forward. Enumeration is ~80% of the exam.

## The loop

```mermaid
flowchart TD
  A["New host / new access level"] --> B["Enumerate everything at this level"]
  B --> C["Note versions, creds, files, config"]
  C --> D{"Actionable finding?"}
  D -->|yes| E["Exploit it -> new access"]
  D -->|no| F["Enumerate deeper / another service"]
  E --> A
  F --> B
```

Every time your access changes — new port, new shell, new user, new host — **restart enumeration from scratch** at that level. A www-data shell sees things nmap never will.

## Layer 1 — Network / port

- Scan **all** 65535 ports, then service/version + scripts on the open ones (see [nmap](../enumeration/nmap-port-scanning.md)).
- Don't tunnel-vision on 80/443. 22, 445, 139, 111, 161, 389, 1433, 5985 are frequent foothold or escalation vectors.

## Layer 2 — Service

For every open port, run its dedicated enumeration (see the [per-port playbook](../enumeration/service-enumeration.md)). For each service, ask:
- What **version** is it, and is there a public exploit?
- Does it allow **anonymous / default creds**?
- Does it **leak** usernames, shares, files, config, or other services?

## Layer 3 — Web (if present)

- Directory + vhost brute force, tech fingerprint, source/comments, default creds, known-CVE for the CMS/version. See [web attacks](../web/web-attacks.md).

## Layer 4 — Post-foothold (local)

Once you have a shell:
- **Stabilise it** (TTY upgrade — see [shells](../exploitation/shells-and-payloads.md)).
- Enumerate the local system for privesc ([Linux](../privilege-escalation/linux-privesc.md) / [Windows](../privilege-escalation/windows-privesc.md)).
- Loot credentials (config files, history, DB, memory) — they often unlock the next host or the domain.

## Layer 5 — Domain / pivot

- Any creds? Spray them across the network and into AD ([AD enum](../active-directory/ad-enumeration.md)).
- Internal-only hosts? Tunnel to them ([pivoting](../pivoting/tunneling-pivoting.md)) and restart the loop from Layer 1.

## A quick per-host checklist

```text
[ ] full TCP port scan (all 65535) + top UDP
[ ] service/version + default scripts on open ports
[ ] per-service enumeration done (not just HTTP)
[ ] web: dirs, vhosts, source, CMS version, default creds
[ ] searchsploit every version string
[ ] creds found? tried everywhere (SSH/SMB/WinRM/web/DB)?
[ ] foothold -> shell stabilised
[ ] local enum (linpeas/winpeas) + manual checks
[ ] privesc -> proof.txt
[ ] loot creds/keys for the next host
```
