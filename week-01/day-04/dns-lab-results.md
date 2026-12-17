# DNS Lab Results — Kali Linux

These notes summarize the terminal capture from the Day 4 DNS exercises. Results are
observations from the captured session and can change over time.

## 1. A-record lookups

All ten A-record queries returned `NOERROR`.

| Domain | IPv4 address(es) observed |
|---|---|
| `example.com` | `104.20.23.154`, `172.66.147.243` |
| `google.com` | `142.251.220.78` |
| `github.com` | `135.235.149.144` |
| `amazon.com` | `98.87.170.74`, `98.82.161.185`, `98.87.170.71` |
| `cloudflare.com` | `104.16.132.229`, `104.16.133.229` |
| `wikipedia.org` | `103.102.166.224` |
| `microsoft.com` | `150.171.109.130` |
| `netflix.com` | `207.45.73.1`, `207.45.72.1` |
| `mozilla.org` | `35.190.14.201` |
| `iana.org` | `192.0.43.8` |

These are time-specific observations, not permanent mappings.

## 2. Other record types queried

- `dig example.com MX` returned `0 .`. This is a Null MX record, indicating that
  `example.com` does not accept email.
- `dig example.com NS` returned `elliott.ns.cloudflare.com` and
  `hera.ns.cloudflare.com`.
- `dig example.com TXT` returned a verification-style token and `v=spf1 -all`.
  The SPF value indicates that the domain's policy authorizes no senders.
- `dig www.github.com CNAME` returned `github.com` as the canonical target.

The capture does not show NS and MX queries for all ten domains; only the records listed
above were queried for these types.

## 3. DNS trace

`dig +trace example.com` and `dig +trace google.com` both completed.

The trace demonstrated the delegation path:

1. Root DNS servers provided the `.com` nameservers.
2. The `.com` TLD nameservers provided the domain's authoritative nameservers.
3. The authoritative nameserver returned the final A-record answer.

For `example.com`, the trace showed Cloudflare authoritative nameservers and returned
`104.20.23.154` and `172.66.147.243`.

For `google.com`, the trace showed `ns1.google.com` through `ns4.google.com` as
authoritative nameservers and returned `142.250.207.206` from `ns2.google.com` in that
trace. This differs from the earlier recursive lookup result; DNS answers can vary by
time, resolver, and location.

## 4. Resolver configuration

The captured `dig` responses identified the recursive resolver as
`10.27.135.159#53`.

`/etc/resolv.conf` and NetworkManager showed:

```text
IPv4 DNS: 10.27.135.159
IPv6 DNS: fd17:625c:f037:2::3
```

The `resolvectl status` command was not available. Attempting to install
`systemd-resolved` failed because the package had no installation candidate in the
configured repositories. `nmcli dev show | grep DNS` was used as an alternative.

The Kali VM network details captured were:

```text
IPv4 address: 10.0.2.15/24
Default gateway: 10.0.2.2
Interface: eth0
```

## 5. Remaining work

- [ ] Query NS and MX records for the remaining domains if the lab requires all ten.
- [ ] Complete the Route 53 private hosted zone exercise.
- [ ] Verify that the second EC2 instance can resolve the private application name.
- [ ] Perform and document a TTL/cache observation.
- [ ] Add screenshots to `screenshots/`.

Do not claim the AWS private-zone or TTL exercises are complete until they have been
performed and the results recorded.
