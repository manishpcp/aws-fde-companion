# Chapter 13: Identity and access for agents

These are listings from the ebook. Use the chapter for context and dependencies. Some snippets need code or AWS resources from the original lab.

| Listing | Book section | Lines | File |
|---|---|---|---|
| ch13-01 | 13.1 Concept / The pattern you will build | 6006-6024 | [diagrams/chapter-flow.mmd](diagrams/chapter-flow.mmd) |
| ch13-02 | 13.3 Lab / Steps / Step 1: Set up | 6124-6126 | [commands.md](commands.md#listing-02) |
| ch13-03 | 13.3 Lab / Steps / Step 2: Read how the agent is registered | 6132-6151 | [terraform/workload-identity.hcl](terraform/workload-identity.hcl) |
| ch13-04 | 13.3 Lab / Steps / Step 3: Read the agent's permissions | 6159-6175 | [terraform/workload-token-policy.hcl](terraform/workload-token-policy.hcl) |
| ch13-05 | 13.3 Lab / Steps / Step 4: Complete the delegation | 6183-6205 | [python/delegated-identity.py](python/delegated-identity.py) |
| ch13-06 | 13.3 Lab / Steps / Step 5: Verify the user | 6213-6224 | [python/verify-cognito-user.py](python/verify-cognito-user.py) |
| ch13-07 | 13.3 Lab / Steps / Step 5: Verify the user | 6232-6251 | [terraform/claims-jwt-authorizer.hcl](terraform/claims-jwt-authorizer.hcl) |
| ch13-08 | 13.3 Lab / Steps / Step 6: Apply the business rules | 6259-6328 | [python/claims-authorization-policy.py](python/claims-authorization-policy.py) |
| ch13-09 | 13.3 Lab / Steps / Step 7: Test offline, then deploy | 6338-6339 | [commands.md](commands.md#listing-09) |
| ch13-10 | 13.3 Lab / Steps / Step 8: Run the scenarios | 6347-6347 | [commands.md](commands.md#listing-10) |
| ch13-11 | 13.3 Lab / Expected result | 6357-6366 | [reference.md](reference.md#listing-11) |
| ch13-12 | 13.3 Lab / Cleanup | 6396-6396 | [commands.md](commands.md#listing-12) |
