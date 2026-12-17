# Week 1 — Day 4: DNS, DHCP, Ports & Protocols

Day 4 learning notes, troubleshooting reference, interview preparation, and practical DNS lab evidence.

## Files

- `ports-protocols.md` — six important service ports and security notes.
- `dns-troubleshooting.md` — common DNS symptoms, commands, and investigation steps.
- `dns-records.md` — A, AAAA, CNAME, MX, TXT, and NS records.
- `dhcp-dora.md` — DHCP Discover, Offer, Request, and Acknowledge flow.
- `interview-questions.md` — five interview questions and answers.
- `dns-lab-results.md` — captured Kali Linux DNS queries, traces, resolver configuration, and network details.
- `aws-route53-private-dns.md` — Route 53 private hosted zone / EC2 integration notes and evidence checklist.
- `screenshots/` — add screenshots from Kali and the AWS console.

## Day 4 completion

The Day 4 study topics and practical DNS commands are documented here. The terminal results in
`dns-lab-results.md` are observations from the supplied Kali session. Add your own AWS console
screenshots and exact EC2 test output to `aws-route53-private-dns.md` / `screenshots/` so the
cloud lab is reproducible and independently verifiable.

## Suggested screenshot names

- `01-dig-a-records.png`
- `02-dig-record-types.png`
- `03-dig-trace-example-com.png`
- `04-dig-trace-google-com.png`
- `05-resolver-network-config.png`
- `06-route53-private-hosted-zone.png`
- `07-ec2-private-dns-resolution.png`

## Security

Never commit AWS access keys, secret keys, passwords, private SSH keys, `.pem` files, or
unredacted account credentials. Redact public account identifiers if you do not want them
visible in a public repository.
