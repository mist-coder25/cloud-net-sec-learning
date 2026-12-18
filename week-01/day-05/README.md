# Day 5 — AWS IAM: identities, policies, roles and least privilege

This folder contains the Day 5 learning artifacts for the Week 1 AWS foundations project.

## Contents

```text
day-05/
├── README.md
├── iam-rules-i-follow.md
├── interview-questions.md
├── flashcards.md
├── evidence/
│   └── README.md
└── policies/
    ├── s3-read-one-bucket.json
    ├── ec2-tagged-start-stop.json
    └── deny-without-mfa.json
```

## Policy 1: `s3-read-one-bucket.json`

- `Version`: Uses the current IAM policy language version.
- `Statement`: Contains the permission statement.
- `Sid`: Human-readable statement identifier.
- `Effect: Allow`: Grants the listed actions, subject to other applicable policy controls.
- `Action`: Allows `s3:GetObject` and `s3:ListBucket`.
- `Resource`: Names the bucket ARN for listing and the object ARN pattern for reading objects.
- Replace `REPLACE_WITH_BUCKET_NAME` in both ARNs before using the policy.
- This policy does not grant object upload or deletion.

## Policy 2: `ec2-tagged-start-stop.json`

- The first statement allows `ec2:StartInstances` and `ec2:StopInstances`.
- Its resource ARN is restricted to EC2 instances.
- The `StringEquals` condition requires the instance resource tag `Env` to equal `lab`.
- The second statement allows `ec2:DescribeInstances`.
- `DescribeInstances` generally requires `Resource: "*"`, because this EC2 list/describe action does not support resource-level restriction in the same way as instance start/stop actions.
- This policy does not grant instance creation.

## Policy 3: `deny-without-mfa.json`

- `Effect: Deny` creates an explicit deny.
- `NotAction` means the deny applies to actions other than the listed exceptions.
- `Resource: "*"` makes the deny apply across resources.
- `BoolIfExists` with `aws:MultiFactorAuthPresent: false` matches when the key is false or absent.
- The exception list is illustrative and must be reviewed for the account's sign-in and MFA-enrollment process.
- This is a permissions-policy exercise, not a complete production MFA enforcement design. Test in a non-production environment and avoid attaching it to your only administrator before validating recovery and enrollment paths.

## IAM evaluation reminders

1. Requests are implicitly denied unless an applicable policy grants them.
2. An applicable explicit deny overrides an allow.
3. Permissions can also be limited by permission boundaries, session policies, service control policies, resource policies, and other applicable controls.
4. A policy simulator result is useful evidence, but it is not a substitute for testing the actual principal and resource safely.

## Validation checklist

- [ ] Validate all three JSON files with IAM Access Analyzer policy validation or the IAM console.
- [ ] Replace the S3 bucket placeholder only in your local test copy if needed.
- [ ] Test allowed and denied cases in the IAM Policy Simulator.
- [ ] Save screenshots in `evidence/` after redacting account IDs, usernames, ARNs where appropriate, and all credentials.
- [ ] Test the auditor role: read succeeds and a write operation is denied.
- [ ] Confirm temporary environment variables are unset after the role test.
- [ ] Do not commit access keys, secret keys, session tokens, credential files, or unredacted terminal output.

## AWS references

- IAM policies: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html
- Policy evaluation logic: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
- IAM roles: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html
- STS AssumeRole: https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html
- IAM security best practices: https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
