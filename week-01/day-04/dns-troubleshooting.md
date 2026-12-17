# DNS Troubleshooting

| Symptom                   | Command                  | What to investigate                                                                                             |
| ------------------------- | ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Domain not resolving      | `dig example.com`        | DNS response status (`NOERROR`, `NXDOMAIN`, `SERVFAIL`, or timeout), answer section, and resolver reachability. |
| Wrong IP returned         | `dig example.com A`      | A record, answer TTL, authoritative value, and possible cached answer.                                          |
| Mail not working          | `dig example.com MX`     | MX records, preference values, target hostnames, and whether targets resolve.                                   |
| Nameserver issue          | `dig example.com NS`     | NS records and parent-zone delegation.                                                                          |
| DNS propagation confusion | `dig +trace example.com` | Delegation path from root to TLD to authoritative nameserver.                                                   |
| Wrong resolver            | `resolvectl status`      | Configured DNS servers and per-link settings. If unavailable, use `cat /etc/resolv.conf` and `nmcli dev show`.  |
| Cached old IP             | `dig app.lab.internal`   | TTL, authoritative record, and recursive resolver cache.                                                        |

## Useful commands

```bash
dig example.com
dig example.com A
dig example.com AAAA
dig example.com MX
dig example.com NS
dig example.com TXT
dig www.github.com CNAME
dig @1.1.1.1 example.com A
dig +trace example.com

# Resolver configuration
resolvectl status
cat /etc/resolv.conf
nmcli dev show | grep DNS
```

## Response status

- `NOERROR`: the DNS query completed successfully; inspect whether an answer is present.
- `NXDOMAIN`: the queried name does not exist in the DNS view that answered.
- `SERVFAIL`: the resolver could not complete resolution; investigate delegation, DNSSEC,
  authoritative server availability, and upstream resolver health.
- Timeout: investigate network reachability, firewall rules, and resolver availability.

## TTL and caching

TTL is the number of seconds a DNS answer may remain in a cache. The remaining TTL normally
decreases as the cached answer ages. Once it expires, a resolver can query again. A low TTL
does not guarantee instant global propagation; cached data, delegation, and resolver behavior
also affect what clients observe.
