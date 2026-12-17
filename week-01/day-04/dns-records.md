# DNS Record Types

DNS records publish information about a DNS name. The examples below use documentation
names and reserved example addresses; they are illustrative, not live configuration.

| Record | Purpose | Example |
|---|---|---|
| A | Maps a hostname to an IPv4 address | `app.example.com. 300 IN A 192.0.2.10` |
| AAAA | Maps a hostname to an IPv6 address | `app.example.com. 300 IN AAAA 2001:db8::10` |
| CNAME | Makes one hostname an alias of another hostname | `www.example.com. 300 IN CNAME app.example.com.` |
| MX | Lists mail exchangers for a domain; lower preference values are preferred | `example.com. 300 IN MX 10 mail.example.com.` |
| TXT | Stores text associated with a name; commonly used for SPF, DKIM, domain verification, and other policies | `example.com. 300 IN TXT "v=spf1 -all"` |
| NS | Identifies the authoritative nameservers for a zone | `example.com. 86400 IN NS ns1.example.net.` |

## Query examples with `dig`

```bash
dig app.example.com A
dig app.example.com AAAA
dig www.example.com CNAME
dig example.com MX
dig example.com TXT
dig example.com NS
```

## Notes

- A is for IPv4; AAAA is for IPv6.
- A CNAME points to another hostname, not directly to an IP address. A CNAME generally
  cannot coexist with other data at the same owner name.
- MX records point to mail-server hostnames, which must themselves resolve.
- TXT records are generic text data; the meaning depends on the application or policy.
- NS records identify the authoritative nameservers for a zone.
- The number after the name in these examples is the TTL in seconds.
