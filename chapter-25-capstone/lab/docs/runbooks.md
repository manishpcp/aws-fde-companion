# Runbooks

Load settings first: `set -a; source .env; set +a`. Escalation contact: Priya Nair.

## 1. The error alarm fires

**Trigger:** `meridian-dev-ch25-errors` is in ALARM. The alarm sends no notification until you add a target.

1. Read recent events: `aws logs tail /aws/lambda/meridian-dev-ch25-agent --since 1h`
2. Return affected requests to Sam's manual queue.
3. For throttling, wait and retry. For access errors, check model access and both IDs in `.env`.
4. **Success:** `make evaluate` passes and the alarm returns to OK.
5. **If not:** stop the agent (runbook 3) and contact Priya.

## 2. The evaluation gate fails

**Trigger:** `make evaluate` exits with an error.

1. Do not release.
2. Open `eval-report.json` and read each mismatch and unsafe approval.
3. Decide whether the code, prompt, guardrail or expected answer is wrong. Anita must agree any change to an expected answer.
4. If the deployed version is affected, check out the last good commit, then run `make deploy`.
5. **Success:** several consecutive runs pass with no unsafe approval.

## 3. Stop the agent or switch the model

**Stop:**

```bash
aws lambda put-function-concurrency --region "$AWS_REGION" \
  --function-name meridian-dev-ch25-agent --reserved-concurrent-executions 0
```

People process returns by hand. **Success:** `make demo` fails with a throttling error.

**Resume:**

```bash
aws lambda delete-function-concurrency --region "$AWS_REGION" \
  --function-name meridian-dev-ch25-agent
```

**Switch model:** change `MODEL_ID` and `BASE_MODEL_ID` in `.env`, run `make deploy` in the sandbox, then `make evaluate`. Release only if it passes.
