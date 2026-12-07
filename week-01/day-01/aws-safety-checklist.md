# AWS Account Safety & Hygiene Checklist

## Account & Identity Guardrails
- [x] **Root MFA Enabled:** Multi-factor authentication activated on the AWS root user.
- [x] **Root Usage Stopped:** Root credentials locked away; no daily console or CLI work performed as root.
- [x] **Dedicated IAM Admin Created:** Created `aws-lab-admin` with `AdministratorAccess` and MFA enabled.
- [x] **Zero Access Keys:** No root access keys and no long-lived IAM user access keys generated.

## Cost & Billing Controls
- [x] **$5 Monthly Budget Alert:** Configured in AWS Billing and Cost Management with email threshold notifications confirmed.
- [x] **Post-Lab Teardown:** EC2 lab instances (`i-0dd91b4016cabc5da`) stopped/terminated immediately after inspection.

## Network & Secrets Hygiene
- [x] **Least-Privilege SSH:** Security Group inbound rules scoped to specific client IPv4 CIDR (`/32`) rather than `0.0.0.0/0`.
- [x] **IMDSv2 Enforced:** Instance metadata service configured to require session tokens (`IMDSv2 Required`).
- [x] **Repository Clean:** `.pem` private keys and credentials excluded via `.gitignore` and never committed to `cloud-netsec-90days`.
