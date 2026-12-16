import ipaddress

vpc = ipaddress.ip_network("10.0.0.0/16")

subnets = [
    ipaddress.ip_network("10.0.0.0/24"),
    ipaddress.ip_network("10.0.1.0/24"),
    ipaddress.ip_network("10.0.10.0/24"),
    ipaddress.ip_network("10.0.11.0/24"),
    ipaddress.ip_network("10.0.20.0/24"),
    ipaddress.ip_network("10.0.21.0/24"),
]

for subnet in subnets:
    if not subnet.subnet_of(vpc):
        raise ValueError(f"Outside VPC: {subnet}")
    print(subnet, "AWS usable IPs:", subnet.num_addresses - 5)

for i, subnet_a in enumerate(subnets):
    for subnet_b in subnets[i + 1:]:
        if subnet_a.overlaps(subnet_b):
            raise ValueError(f"Overlap: {subnet_a} and {subnet_b}")

print("SUCCESS: All subnets are inside VPC.")
print("SUCCESS: No overlapping subnets.")
