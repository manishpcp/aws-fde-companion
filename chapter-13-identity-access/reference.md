# Examples and expected output

Chapter 13. Reference examples from the manuscript.

## Listing 11

13.3 Lab / Expected result. `ebook.md` lines 6227-6236.

```text
1 sam    approve MF-CLM-000001           200 approved_within_limit
2 sam    approve MF-CLM-000002           403 above_agent_limit
         escalate MF-CLM-000002          200 escalated (under_review)
3 sam    approve MF-CLM-000004           403 filed_late
         reject  MF-CLM-000004           403 agent_cannot_reject
4 priya  read MF-CLM-000003              403 user_not_a_claims_handler
5 -      agent token, no user token      401 invalid_user
6 -      agent role scans DynamoDB       AccessDeniedException
7 sam    decide with claims/read token   403 Forbidden
8 sam    repeat scenario 1               200 approved_within_limit (replayed)
```
