# Nmap & port scanning

[← Back to index](../README.md)

> Scan **all** ports first, then go deep on what's open. Missing a high port (e.g. 5985 WinRM, 8080) loses you the box.

## The standard workflow

```bash
# 1) fast full TCP sweep — find every open port
sudo nmap -p- --min-rate 1000 -T4 $IP -oN nmap/allports.txt

# 2) pull the open ports into a variable
ports=$(grep '^[0-9]' nmap/allports.txt | cut -d/ -f1 | tr '\n' ',' | sed 's/,$//')

# 3) deep scan: version + default scripts on just those ports
sudo nmap -p$ports -sC -sV -A $IP -oN nmap/detailed.txt

# 4) top UDP (slow — run in background while you work)
sudo nmap -sU --top-ports 100 $IP -oN nmap/udp.txt
```

## Scan types & flags

| Flag | Meaning |
|---|---|
| `-p-` | all 65535 TCP ports |
| `-sS` | SYN "stealth" scan (default as root) |
| `-sU` | UDP scan (slow; SNMP/161, DNS/53, TFTP/69, SNMP leaks are worth it) |
| `-sC` | default NSE scripts (`--script=default`) |
| `-sV` | service/version detection |
| `-A` | OS + version + scripts + traceroute |
| `--min-rate 1000` | send ≥1000 pkts/s (speed) |
| `-T4` | aggressive timing |
| `-Pn` | skip host discovery (host blocks ping) |
| `-oN / -oA` | save normal / all formats |

## Targeted NSE scripts

```bash
# vuln checks (single-target, allowed; NOT a mass scanner)
nmap -p$ports --script vuln $IP -oN nmap/vuln.txt
# category or service-specific
nmap -p445 --script "smb-enum*,smb-vuln*" $IP
nmap -p80  --script "http-enum,http-title,http-headers" $IP
```

## Tips

- Host not responding to ping? add **`-Pn`**.
- Slow network? drop `--min-rate`, raise `--max-retries 2`.
- Always re-scan after a pivot — internal hosts have their own port sets (scan from the pivot or via proxychains with `-sT -Pn`).
- Through a SOCKS proxy nmap must use **`-sT -Pn`** (no raw packets): `proxychains nmap -sT -Pn -p<ports> $INTERNAL_IP`.
- `autorecon` / `nmapAutomator` automate this loop (allowed — they enumerate, they don't auto-exploit).
