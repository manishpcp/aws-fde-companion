# Architecture

```mermaid
flowchart LR
    U[Operator: make demo or evaluate] --> L[Lambda meridian-dev-ch25-agent]
    L --> G[Bedrock guardrail]
    L --> M[Bedrock model via US inference profile]
    L --> D[(DynamoDB decisions)]
    L --> C[CloudWatch logs and error alarm]
```

## Request flow

1. Look up the return. Unknown IDs get a 404 result.
2. Unless `dry_run` is set, replay any saved decision.
3. Run the rule checks. Any failure records `needs_human` without a model call.
4. Screen the description with the guardrail.
5. Run the agent loop: `get_shipment`, `search_policy`, `record_decision`.
6. Apply the gate, save with a conditional write and log IDs, codes and token counts.

## Decisions

| Decision | Reason | Revisit when |
|---|---|---|
| One agent, hand-written loop | Readable at handover | Return types need distinct skills |
| Rules and gate in code | Testable and independent of the model | Never for authority limits |
| Records packaged with the function | Keeps the lab self-contained | Real systems hold the data |
| Direct invocation only | No public surface | An authenticated caller exists |
| Local Terraform state | Single learner | A team operates it |

## Data location

The default inference profile can process requests in more than one US Region. Review this before using any real Indian or EU personal data.
