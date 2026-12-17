# DNS Troubleshooting

Use the command to collect evidence, then interpret the response rather than assuming
that every failed lookup has the same cause.

| Symptom | Command | What to investigate |
|---|---|---|
| Domain not resolving | `dig example.com` | DNS response status (`NOERROR`, `NXDOMAIN`, `SERVFAIL`, or timeout), answer section, and connectivity to the resolver. |
| Wrong IP returned | `dig example.com A` | A record, answer TTL, whether the authoritative record is correct, and whether a recursive resolver has a cached answer. |
| Mail not working | `dig example.com MX` | MX records, priorities, target hostnames, and whether the targets resolve. |
| Nameserver issue | `dig example.com NS` | NS records and whether the parent-zone delegation matches the zone's authoritative nameservers. |
| DNS propagation confusion | `dig +trace example.com` | The delegation chain from root to TLD to authoritative nameserver; compare authoritative answers with recursive answers. |
| Wrong resolver | `resolvectl status` | Configured DNS server and per-link DNS settings. If `resolvectl` is unavailable, check `cat /etc/resolv.conf` and `nmcli dev show`. |
| Cached old IP | `dig app.lab.internal` | Answer TTL, record value on the authoritative server, and resolver cache. Compare recursive and authoritative answers. |

## Useful commands

```bash
# Query the default recursive resolver
dig example.com

# Query a specific record type
dig example.com A
dig example.com AAAA
dig example.com MX
dig example.com NS
dig example.com TXT

# Ask a particular resolver
dig @1.1.1.1 example.com A

# Trace delegation from the DNS root
dig +trace example.com

# Show configured DNS servers (systemd-resolved systems)
resolvectl status

# Common NetworkManager/Kali alternatives
cat /etc/resolv.conf
nmcli dev show | grep DNS
```

## Interpreting common DNS statuses

- `NOERROR`: the query completed successfully; inspect whether an answer is present.
- `NXDOMAIN`: the queried name does not exist according to the responding DNS view.
- `SERVFAIL`: the resolver could not complete resolution; investigate delegation, DNSSEC,
  authoritative availability, or upstream resolver problems.
- Timeout: investigate network reachability, firewall rules, and resolver availability.

## TTL and caching

TTL is the number of seconds a DNS answer may remain in a cache. A resolver normally
decrements the remaining TTL as time passes. After expiry, it can query again. A low TTL
does not guarantee instant global propagation; caches, delegation, and resolver behavior
also matter.
