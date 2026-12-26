# Examples and expected output

Chapter 4. Reference examples from the manuscript.

## Listing 15

4.3 Lab / Step 8: Set up Kiro. `ebook.md` lines 1784-1792.

```markdown
# Workbench rules

- Use only synthetic data. Never add real names, emails or claim records.
- Never create IAM users or access keys.
- Never hardcode model IDs, account IDs or secrets.
- Use AWS_PROFILE=meridian-ch04. Never use the administrator profile.
- Ask before running any command that creates, changes or deletes resources.
- Python 3.13. Terraform resources are named meridian-dev-ch04-purpose.
- Every model call sets a maximum number of output tokens.
```

## Listing 16

4.3 Lab / Step 9: Finish the check script with Kiro. `ebook.md` lines 1806-1807.

```text
Complete the TODOs in starter/workbench_check.py. Follow the steering rules.
Do not change the tests. Show me the diff before writing.
```

## Listing 20

4.3 Lab / Step 10: Run the check as the developer. `ebook.md` lines 1840-1843.

```text
PASS identity  assumed role meridian-dev-ch04-developer
PASS budget    meridian-dev-ch04-budget, limit 50.0 USD
PASS boundary  meridian-dev-ch04-boundary attached
PASS model     model answered, 24 tokens used
```
