# AWS Route 53 Private DNS — Lab Record

This page is included in the Day 4 repository for the private DNS integration exercise.

## Objective

Create a Route 53 private hosted zone and make a private DNS name resolve from EC2 instances
associated with the relevant VPC.

## Architecture to document

```text
EC2 instance 1  ----                    \---- VPC DNS resolver ---- Route 53 private hosted zone
EC2 instance 2  ----/                         app.lab.internal -> private IP
```

## Configuration checklist

- [ ] Create or identify the VPC used by the EC2 instances.
- [ ] Enable VPC DNS resolution and DNS hostnames.
- [ ] Create a Route 53 private hosted zone, for example `lab.internal`.
- [ ] Associate the private hosted zone with the correct VPC.
- [ ] Create the required private record, for example `app.lab.internal`.
- [ ] Confirm the record points to the intended private IP address.
- [ ] Confirm both EC2 instances are in the associated VPC or another associated VPC.
- [ ] Test name resolution from the second EC2 instance.

## Validation commands

Run these from the EC2 instance that should resolve the private name:

```bash
# Check the private record
dig app.lab.internal

# Show only the answer
dig app.lab.internal +short

# Check the resolver used
cat /etc/resolv.conf

# Test connectivity to the private IP if the service is listening
ping -c 4 app.lab.internal
```

A successful DNS lookup should return the private IP configured in the Route 53 record.
A successful ping is not required to prove DNS resolution; ICMP may be blocked by security
groups or host firewalls.

## Add your actual lab evidence

Record the values from your completed AWS exercise:

| Item | Your lab value |
|---|---|
| AWS Region | Add your region |
| VPC ID/name | Add your VPC |
| Private hosted zone | `lab.internal` or your actual zone |
| DNS record | `app.lab.internal` or your actual record |
| Record type | A / other |
| Record target | Add private IP |
| EC2 instance 1 | Add instance name/private IP |
| EC2 instance 2 | Add instance name/private IP |
| `dig +short` output from EC2 instance 2 | Paste actual output |

Add screenshots of the hosted zone, VPC association, record set, and EC2 terminal test to
`screenshots/`. Do not include AWS credentials or secret material.
