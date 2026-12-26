# fde-aws-25-capstone

Chapter 25, "Capstone: returns processing, two-week deployment from interview to handover", of *Forward Deployed Engineer on AWS with AI*.

## Goal

Route freight return requests to `approved` or `needs_human`, with the authority limit enforced in code. Meridian Freight is fictional and all data is synthetic.

## Architecture

One Lambda function, Amazon Bedrock (Converse API and a guardrail), one DynamoDB table, a CloudWatch log group and an error alarm. There is no public endpoint. See [docs/architecture.md](docs/architecture.md).

## Prerequisites

- An AWS account for experiments and AWS CLI v2 with temporary credentials
- Python 3.13, Terraform 1.17, `make`, and Linux, macOS or WSL
- Access to the model in `.env` (Anthropic models need a one-time use case form)

## Versions

| Item | Version |
|---|---|
| Python | 3.13 |
| Terraform | ~> 1.17.0 |
| hashicorp/aws | 6.75.0 |
| hashicorp/archive | ~> 2.7 [VERIFY] |
| boto3 | 1.45.8 |
| pytest | 9.2.0 |

## Cost

The resources are billable and so are model and guardrail calls. Check current pricing, set an AWS Budgets alert and run `make destroy` when you finish. `scripts/cost.py` estimates model cost from your own evaluation run.

## Quickstart

```bash
make setup
set -a; source .env; set +a
make test
aws bedrock-runtime converse --region "$AWS_REGION" --model-id "$MODEL_ID" \
  --messages '[{"role":"user","content":[{"text":"Reply OK"}]}]'
make deploy
make demo
make evaluate
```

To do the lab, complete `TODO 1` in `starter/rules.py` and `TODO 2` in `starter/agent.py`, check with `make test SRC=starter`, then deploy with `make deploy SRC=starter`. Tests against the unfinished starter are meant to fail.

## Cleanup

```bash
make destroy
```

Terraform state is stored locally in `terraform/`. Keep it until you have destroyed the resources.

## Layout

| Path | Contents |
|---|---|
| `data/` | Provided records and policies. `returns.jsonl`, `RET-01` and shipments 000006 to 000008 are capstone additions |
| `starter/`, `solution/` | Lab code with TODOs, and the complete code |
| `scripts/` | Demo, evaluation gate, cost estimate |
| `tests/` | Offline tests with a fake model |
| `docs/` | Architecture, customer artifact, threat model, runbooks, demo script |

## Verification status

The Python tests run offline. The Terraform and the live AWS calls have not been run. Treat the first `terraform validate`, `plan` and `make evaluate` as part of your checks.
