# Day 5 — IAM Flashcards

| Front | Back |
|---|---|
| What is an IAM user? | An AWS identity that can have long-term credentials. |
| What is an IAM group? | A collection of IAM users whose permissions can be managed together. |
| What is an IAM role? | An identity assumed by a trusted principal to obtain temporary credentials. |
| What does `Effect` specify? | Whether a statement allows or denies matching requests. |
| What is the default IAM decision? | Implicit deny. |
| Which wins when both apply: explicit Allow or explicit Deny? | Explicit Deny. |
| What is least privilege? | Grant only the permissions needed for a task. |
| What does STS provide? | Temporary AWS security credentials. |
| What three credentials does AssumeRole return? | Access key ID, secret access key, and session token. |
| Why must AWS keys never be committed to Git? | Exposure can enable unauthorized AWS API access. |
