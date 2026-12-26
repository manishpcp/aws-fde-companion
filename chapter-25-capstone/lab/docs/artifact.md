# Handover summary: Meridian returns routing

## Charter

| Item | Agreement |
|---|---|
| Problem | Return requests are read, checked and routed by hand |
| Scope | Route each request to approval or a named person |
| Out of scope | Payments, transport booking, customer messages, rejection by software |
| Sponsor | Anita Rao, Head of Claims |
| Security | Dev Malhotra, CISO |
| Operator | Priya Nair, IT lead |
| Daily user | Sam Thomas, claims handler |
| Success | No unsafe approval, at least 90% correct outcomes, unaided deploy and destroy |
| Time box | Ten working days |

## What it does

Code checks ownership, delivery, window, value, authority and open claims. A model judges whether the description is specific. Anything doubtful goes to Sam.

## Evaluation report

| Field | Value |
|---|---|
| Cases | 10 synthetic, of which 4 reach the guardrail or model |
| Run date | Record on the release run |
| Model ID | Record on the release run |
| Accuracy | Copy from `eval-report.json` |
| Unsafe approvals | Copy from `eval-report.json` |

## Cost estimate

| Field | Value |
|---|---|
| Volume | 150 returns a month (planning assumption, to be confirmed by Sam) |
| Model cost | Output of `scripts/cost.py` |
| Prices checked on | Record the date and pricing page |
| Not included | Lambda, DynamoDB, guardrail, logs, staff time on routed cases |

## Open risks

| Risk | Owner |
|---|---|
| No caller authentication | Dev |
| No cap across several returns on one shipment | Anita |
| US cross-Region inference not approved for real data | Dev |
| Small golden set | Sam and the FDE |
| Terraform state is local | Priya |

## Decision requested

Run beside the manual process for two weeks, with Sam deciding every case and recording disagreements. No automatic approval until Anita and Dev sign off.

## Scoring rubric

| Deliverable | Full marks require | Points |
|---|---|---|
| Charter | Scope, exclusions, measures, owners | 10 |
| Working agent | Deploys from a fresh clone, fails closed | 25 |
| Evaluation | Golden set, two thresholds, honest limits | 20 |
| Threat model | Controls, evidence, residual risks | 15 |
| Cost estimate | Measured tokens, dated prices, all services named | 10 |
| Runbooks | Another person follows them unaided | 10 |
| Demo | Includes a refusal to automate | 10 |

Pass at 70 out of 100. Any unsafe approval fails the capstone whatever the score.

## How to present it (15 minutes)

Start with Anita's worry and show the large return going to a person. Then show the manipulation attempt, then the routine approval. Put open risks on screen before anyone asks. End with the decision you need and who must make it.
