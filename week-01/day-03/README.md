
# Day 3 - IP Addressing and Subnetting

## Topics Covered

- IPv4 structure and binary conversion
- RFC 1918 private IP ranges
- CIDR notation and subnet masks
- Network and broadcast addresses
- Block size calculations
- VLSM
- IPv6 fundamentals
- AWS VPC subnet planning
- Python ipaddress module

## Python Subnet Calculator

Run:

python3 scripts/subnet_calc.py 192.168.10.77/27

The script calculates:

- Network address
- Subnet mask
- Broadcast address
- First usable address
- Last usable address
- Usable host count

## IP Plan

VPC CIDR: 10.0.0.0/16

Availability Zones: 2

Subnet tiers:
- Public
- Application
- Database

Each subnet uses /24.

AWS usable IPv4 addresses per subnet: 251.

## Verification

Run:

python3 verify_ip_plan.py

## Learning Outcome

Understand manual IPv4 subnetting,
VLSM, IPv6 basics and cloud IP planning.
