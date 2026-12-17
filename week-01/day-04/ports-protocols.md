# Ports and Protocols

| Port | Transport | Service | Purpose | Security note |
|---:|---|---|---|---|
| 22 | TCP | SSH | Secure remote administration | Restrict source IPs; use keys and disable password login where practical. |
| 53 | UDP and TCP | DNS | Name resolution; TCP is also used for larger responses and zone transfers | Permit only required DNS traffic; restrict zone transfers. |
| 80 | TCP | HTTP | Unencrypted web traffic | Redirect public sites to HTTPS. |
| 443 | TCP | HTTPS | Encrypted web traffic using TLS | Keep TLS configuration and certificates current. |
| 3306 | TCP | MySQL | MySQL database connections | Do not expose publicly; allow only trusted application hosts or private networks. |
| 3389 | TCP (and sometimes UDP) | RDP | Remote Windows desktop access | Avoid direct internet exposure; use VPN, bastion, or managed remote access. |

## Key points

- A port identifies an application/service endpoint on a host.
- TCP is connection-oriented; UDP is connectionless.
- DNS commonly uses UDP/53, but TCP/53 is also important.
- Open only the ports required by the workload and restrict source addresses.
