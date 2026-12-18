# IAM Rules I Follow

1. I do not use the AWS root user for routine administration.
2. I enable MFA for human access wherever supported.
3. I prefer IAM roles and temporary credentials over long-lived access keys.
4. I follow least privilege and grant only the permissions needed for a task.
5. I avoid broad `Action: "*"` and `Resource: "*"` permissions unless there is a documented, justified need.
6. I never commit AWS access keys, secret keys, session tokens, or credential files to Git.
7. I do not share personal credentials; each person or workload uses its own identity.
8. I remove unused users, access keys, roles, and permissions.
9. I review permissions and access-key usage regularly.
10. I use temporary STS credentials for role-based access and verify which identity is active.
11. I test policy changes in a safe environment before applying them to production.
12. I protect administrator access with a tested recovery path so an MFA or policy change cannot lock out the account.
