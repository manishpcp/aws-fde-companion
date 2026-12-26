# Threat model

| Threat | Control | Evidence | Status | Residual risk |
|---|---|---|---|---|
| Description tries to override instructions | Guardrail, system prompt, gate | Case MF-RET-000009 | To be collected | Subtle attack on a small, eligible return |
| Approval above authority | Rule check and gate | `tests/test_agent.py` | Tested offline | Limit changed without review |
| Settling goods twice | Open-claim check | Case MF-RET-000005 | Tested offline | Claim filed after approval; several returns on one shipment |
| Duplicate submission | Saved record and conditional write | Replay test | Tested offline | Concurrent first calls both invoke the model |
| Personal data in logs | Log only IDs, codes and counts | Code review, log sample | Log sample to be collected | Future debug statements |
| Caller spoofs a customer | None in this lab | Not tested | Open | Needs authenticated identity before production |

The model's `reason` text is saved in DynamoDB and returned to the caller, not logged. The prompt asks it to omit names and places, which is not a guarantee.
