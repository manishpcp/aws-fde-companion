# Examples and expected output

Chapter 23. Reference examples from the manuscript.

## Listing 09

23.3 Lab / Step 5: run the pause and resume drill. `ebook.md` lines 10829-10829.

```text
paused=(409, 'under_review') resumed=(200, 'approved') passed=True
```

## Listing 10

23.3 Lab / Step 6: review the runbook for the fault. `ebook.md` lines 10841-10867.

```markdown
# Runbook: decision errors

Trigger: alarm meridian-dev-ch23-decision-errors is in ALARM.
Impact: the claims service may be failing to record decisions.
Owner: Priya Nair. Backup: Sam Thomas.
Before you start: use the AWS CLI profile meridian-operator, Region us-east-1.

1. Pause the agent:
   aws ssm start-automation-execution --profile meridian-operator \
     --document-name meridian-dev-ch23-pause-agent \
     --parameters Reason="decision errors alarm"
2. Note the AutomationExecutionId, then check that it succeeded:
   aws ssm get-automation-execution --profile meridian-operator \
     --automation-execution-id <ID> \
     --query AutomationExecution.AutomationExecutionStatus
3. Check the switch. Expected value: human_only
   aws ssm get-parameter --profile meridian-operator \
     --name /meridian-dev-ch23/decision-mode --query Parameter.Value
4. Find the error code:
   aws logs filter-log-events --profile meridian-operator \
     --log-group-name /aws/lambda/meridian-dev-ch23-api \
     --filter-pattern DECISION_ERROR
5. Tell Anita Rao that claims need a person.

Undo: follow pause-resume.md, only after the cause is fixed and Anita Rao agrees.
Escalate: if step 1 or 2 fails, or errors continue after 15 minutes, call the
infrastructure administrator. Do not edit resources by hand.
```

## Listing 12

23.3 Lab / Step 7: inject a fault. `ebook.md` lines 10887-10887.

```text
fault injected, API returned 500
```

## Listing 16

23.3 Lab / Step 9: pass the readiness gate. `ebook.md` lines 10927-10928.

```text
decision-error-alarm: no passed drill by a customer operator
claims-api: no passed drill by a customer operator
```

## Listing 17

23.3 Lab / Step 9: pass the readiness gate. `ebook.md` lines 10936-10936.

```text
READY: every component is owned and drilled
```
