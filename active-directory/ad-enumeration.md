# Active Directory — enumeration

[← Back to index](../README.md) · AD set = **40 points**, the single biggest block. The exam hands you a breach-scenario foothold (a user or a shell); enumerate relentlessly from there.

> Port **88** = Domain Controller. Add the domain + DC to `/etc/hosts` first: `echo "$DC_IP dc01.$DOMAIN $DOMAIN" | sudo tee -a /etc/hosts`.

## With no creds yet (from a foothold host / anonymous)

```bash
netexec smb $DC                                  # domain name, DC hostname
netexec smb $DC -u '' -p '' --users             # null session user list (sometimes)
enum4linux-ng -A $DC
kerbrute userenum -d $DOMAIN --dc $DC /usr/share/seclists/Usernames/xato-net-10-million-usernames.txt
ldapsearch -x -H ldap://$DC -b "DC=${DOMAIN%%.*},DC=${DOMAIN#*.}"   # anonymous bind?
```

## With a valid credential (user:pass or user:hash)

```bash
# validate the cred everywhere
netexec smb $DC -u $USER -p $PASS
netexec smb $DC -u $USER -p $PASS --users --groups --pass-pol --shares
netexec ldap $DC -u $USER -p $PASS --users
# dump ALL domain objects for offline analysis
ldapdomaindump -u "$DOMAIN\\$USER" -p $PASS ldap://$DC -o ldapdump/
# impacket user/share/GPP enum
impacket-GetADUsers -all $DOMAIN/$USER:$PASS -dc-ip $DC
impacket-samrdump $DOMAIN/$USER:$PASS@$DC
```

## BloodHound (map the attack paths)

```bash
# collect (Python collector works remotely from Kali — no binary on target)
bloodhound-python -u $USER -p $PASS -d $DOMAIN -dc dc01.$DOMAIN -c all -ns $DC_IP
# or run SharpHound.exe / .ps1 on a domain host, then import the .zip/.json into BloodHound CE
```
In BloodHound, run: **Shortest paths to Domain Admins**, mark your owned user as *Owned*, and inspect its *Outbound Object Control* and *Group Delinations*. Look for Kerberoastable/AS-REP-able users, `GenericAll`/`WriteDacl` edges, and sessions of privileged users.

## What to hunt for

```mermaid
flowchart TD
  A["valid domain cred"] --> B["enumerate users/groups/computers/shares"]
  B --> C["BloodHound attack paths"]
  C --> D{"quick wins?"}
  D -->|AS-REP roastable| E["AS-REP roast -> crack"]
  D -->|SPN set| F["Kerberoast -> crack"]
  D -->|password reuse| G["spray other users/hosts"]
  D -->|ACL edge| H["abuse GenericAll/WriteDACL etc."]
  D -->|GPP / shares| I["cpassword / creds in SYSVOL"]
```

- **SYSVOL / GPP:** `netexec smb $DC -u $USER -p $PASS -M gpp_password` (decryptable `cpassword`).
- **User `description` fields** frequently contain passwords (`ldapdomaindump`).
- **Shares:** `netexec smb $DC -u $USER -p $PASS -M spider_plus` to loot readable shares.
- Note every hostname — the other two AD machines are your pivot targets.
