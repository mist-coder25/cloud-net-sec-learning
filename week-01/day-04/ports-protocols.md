# Ports and Protocols

| Port | Protocol                   | Service | Purpose                                                                  | Security considerations                                                                        |
| ---: | -------------------------- | ------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
|   22 | TCP                        | SSH     | Secure remote administration of Linux/Unix systems and network devices   | Restrict source IPs, prefer key-based authentication, and disable unnecessary password access. |
|   53 | UDP and TCP                | DNS     | Resolves names; TCP is also used for larger responses and zone transfers | Allow only required DNS traffic and restrict zone transfers to trusted servers.                |
|   80 | TCP                        | HTTP    | Unencrypted web traffic                                                  | Redirect public web traffic to HTTPS where possible.                                           |
|  443 | TCP                        | HTTPS   | Encrypted web traffic using TLS                                          | Maintain valid certificates and secure TLS configuration.                                      |
| 3306 | TCP                        | MySQL   | MySQL database connections                                               | Do not expose publicly; allow only trusted application hosts or private networks.              |
| 3389 | TCP (UDP may also be used) | RDP     | Remote Windows desktop access                                            | Avoid direct internet exposure; use VPN, bastion, or managed remote access.                    |

## Quick revision

- A port identifies a service endpoint on a host.
- TCP is connection-oriented; UDP is connectionless.
- DNS commonly uses UDP/53 and can also use TCP/53.
- Open only the ports required by the workload and limit source addresses.
