# Day 5 — IAM Interview Questions and Answers

1. **What is the difference between an IAM user and an IAM role?**  
   A user is an IAM identity that can have long-term credentials. A role is assumed by a trusted principal and provides temporary credentials.

2. **What is an IAM group?**  
   A group is a way to manage permissions for a collection of IAM users. Roles are not members of IAM groups.

3. **What are the main elements of an IAM policy statement?**  
   Common elements include `Effect`, `Action` or `NotAction`, `Resource` or `NotResource`, and optional `Condition`; a statement can also have a `Sid`.

4. **What happens when no policy allows an action?**  
   The request is implicitly denied by default.

5. **What happens when an explicit Deny and an Allow both apply?**  
   The explicit Deny takes precedence.

6. **What does least privilege mean?**  
   Grant only the minimum permissions required to perform a specific task.

7. **Why can `Action: "*"` and `Resource: "*"` be dangerous?**  
   They can grant broad access beyond the task's actual requirements and increase the impact of compromised credentials.

8. **What is AWS STS?**  
   AWS Security Token Service issues temporary security credentials for identities and sessions.

9. **What does `AssumeRole` return?**  
   Temporary access key ID, secret access key, session token, and an expiration timestamp.

10. **Why should access keys never be committed to Git?**  
    A repository may become public or be accessed by others; exposed keys can be used to make unauthorized AWS API calls. Revoke exposed keys immediately and investigate their use.
