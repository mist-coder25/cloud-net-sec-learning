# Day 1 — Networking Foundations, Cloud Security Models & Lab Baseline

## 1. Core Theory & Security Concepts

### OSI vs. TCP/IP Models
| OSI Layer | TCP/IP Layer | Core Function | Common Protocols / Devices |
| :--- | :--- | :--- | :--- |
| **7. Application** | **Application** | End-user network services & APIs | HTTP/HTTPS, DNS, SSH, SMTP |
| **6. Presentation** | **Application** | Encryption, encoding, compression | TLS/SSL, JPEG, UTF-8 |
| **5. Session** | **Application** | Session establishment & teardown | NetBIOS, RPC, TLS sessions |
| **4. Transport** | **Transport** | End-to-end delivery, ports, reliability | TCP (ports 22, 443), UDP (port 53) |
| **3. Network** | **Internet** | Logical addressing & packet routing | IPv4, IPv6, ICMP, Routers |
| **2. Data Link** | **Network Access** | Physical addressing (MAC) & framing | Ethernet, Wi-Fi, ARP, Switches |
| **1. Physical** | **Network Access** | Raw bit transmission over media | Fiber, copper cables, RF signals |

### Data Encapsulation (Top-Down) & De-encapsulation (Bottom-Up)
As application data moves down the sender's stack, each layer wraps the payload with its own header (and trailer at Layer 2):
- **Application Data** → **Segment / Datagram** (Transport: adds source/destination ports) → **Packet** (Network: adds source/destination IP addresses) → **Frame** (Data Link: adds source/destination MAC addresses + FCS trailer) → **Bits** (Physical: electrical/optical/radio signals).
- The receiver reverses the process (**de-encapsulation**), stripping each header layer by layer up to the application.

### How a Web Request Travels (`https://example.com`)
1. **DNS Resolution:** Browser checks local/OS DNS caches; if uncached, queries the recursive resolver (root → TLD → authoritative nameserver) to resolve the domain to an IP address.
2. **ARP & Local Framing:** The OS checks its routing table; if the destination is outside the local subnet, it uses ARP to find the default gateway's MAC address and frames the packet for the router.
3. **TCP Three-Way Handshake:** Client and server establish a reliable connection over port `443` (`SYN` → `SYN-ACK` → `ACK`).
4. **TLS Handshake:** Client and server negotiate TLS version/cipher suites, verify the server's X.509 certificate, and derive symmetric session keys.
5. **HTTP Request & Response:** Client sends an encrypted `GET / HTTP/1.1` (or HTTP/2/3) request; the web server processes it and returns an encrypted HTTP response (`200 OK` + HTML/assets) for the browser to render.

### CIA Triad
- **Confidentiality:** Ensuring data is accessible only to authorized identities (e.g., SSH key-based authentication, TLS encryption, MFA, restricting Security Group CIDRs).
- **Integrity:** Ensuring data and systems are accurate and unaltered by unauthorized parties (e.g., SSH host key fingerprint verification, checksums, IMDSv2 token requirements).
- **Availability:** Ensuring systems and services remain accessible when needed (e.g., monitoring resource limits, preventing misconfigured firewall rules from blocking legitimate traffic).

### AWS Shared Responsibility Model
- **AWS ("Security OF the Cloud"):** Responsible for physical data centers, hardware, hypervisors, physical networking, and managed infrastructure services.
- **Customer ("Security IN the Cloud"):** Responsible for guest OS patches (`apt update`), IAM users/roles/MFA, Security Group firewall rules, SSH key management, network configuration, and application/data security.

---

## 2. Hands-On Lab Execution

### Local VirtualBox Environment
- Installed **Oracle VirtualBox** and provisioned two VMs:
  1. **`aegis-node` (Ubuntu Server):** Verified kernel, network interface, and listening ports.
  2. **Kali Linux (`kali-linux-2026.3`):** Resolved initial login freeze/blinking Caps Lock by adjusting display/CPU settings, rotated the default `kali` password via `passwd`, verified `uname -a`, `ip a`, and `sudo ss -tulpn` (`10.0.2.15/24`, zero listening ports), and saved a `Clean Base Kali` snapshot.

### AWS EC2 Lab (`aegis-cloud-01` / `i-0dd91b4016cabc5da`)
- Launched a `t3.micro` Ubuntu 26.04.1 LTS instance in `ap-south-1` with **IMDSv2 Required** and key pair `cloud-lab-key`.
- **Troubleshooting Win:** Initial SSH connection (`ssh -i cloud-lab-key.pem ubuntu@13.235.87.229`) timed out because the Security Group inbound rule only allowed IPv6 (`2401:4900::/32`) on TCP port `22`, while the instance had no IPv6 address and the client connected over IPv4 (`106.221.212.224`). Adding an IPv4 SSH rule for `106.221.212.224/32` resolved the timeout immediately.
- **Baseline Inspection Findings:**
  - `uname -a`: `Linux ip-172-31-11-228 7.0.0-1021-aws x86_64 GNU/Linux` (AWS cloud-optimized kernel).
  - `ip a`: Interface `ens5` configured with VPC private IPv4 `172.31.11.228/20` and jumbo frame MTU `9001` (public IP `13.235.87.229` mapped at the VPC boundary).
  - `sudo ss -tulpn`: Confirmed `sshd` listening on `0.0.0.0:22` and `[::]:22`, `systemd-resolve` on `127.0.0.53:53` / `127.0.0.54:53`, `chronyd` on `127.0.0.1:323`, and `systemd-network` DHCP client on port `68`.
- **Cleanup:** Exited SSH cleanly and stopped/terminated `i-0dd91b4016cabc5da` in the EC2 console.
