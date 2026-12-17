# Day 4 — DNS, DHCP, Ports & Protocols

Week 1 foundations documentation and lab notes.

## Contents

- [Ports and protocols](ports-protocols.md)
- [DNS troubleshooting](dns-troubleshooting.md)
- [DNS records](dns-records.md)
- [DHCP DORA](dhcp-dora.md)
- [Interview questions](interview-questions.md)
- [DNS lab results](dns-lab-results.md)
- `screenshots/` — add terminal and AWS console screenshots here.

## Evidence status

The Kali DNS queries and resolver checks are documented in `dns-lab-results.md`.
The `resolvectl status` command was unavailable in this Kali environment; NetworkManager
and `/etc/resolv.conf` were used instead.

Do not mark the AWS Route 53 private hosted zone exercise complete until you have
created and tested it with your EC2 instances and added your own evidence.

## Add screenshots

Save relevant screenshots in `screenshots/`, for example:

- `dig-a-records.png`
- `dig-trace-example.png`
- `resolver-config.png`
- `route53-private-zone.png`
- `ec2-private-dns-test.png`
