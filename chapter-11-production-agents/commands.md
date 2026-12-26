# Shell commands

Chapter 11. Review the source section and prerequisites before running any command.

## Listing 02

11.3 Lab: deploy to AgentCore Runtime with Memory / Step 1: configure. `ebook.md` lines 4996-4997.

```bash
AWS_REGION=us-east-1
MODEL_ID=us.amazon.nova-2-lite-v1:0
```

## Listing 03

11.3 Lab: deploy to AgentCore Runtime with Memory / Step 2: set up and test the rules. `ebook.md` lines 5005-5006.

```bash
make setup
make test
```

## Listing 09

11.3 Lab: deploy to AgentCore Runtime with Memory / Step 6: package and deploy. `ebook.md` lines 5157-5158.

```bash
make deploy                 # your reference run
make deploy SRC=starter     # or deploy your own code
```

## Listing 11

11.3 Lab: deploy to AgentCore Runtime with Memory / Step 7: run the demonstration. `ebook.md` lines 5176-5176.

```bash
make demo
```

## Listing 14

11.3 Lab: deploy to AgentCore Runtime with Memory / Step 8: inspect what was stored. `ebook.md` lines 5216-5224.

```bash
source .env
TABLE=meridian-dev-ch11-decisions
aws dynamodb scan --table-name "$TABLE" --region "$AWS_REGION"

MEMORY_ID=$(terraform -chdir=terraform output -raw memory_id)
aws bedrock-agentcore retrieve-memory-records \
  --region "$AWS_REGION" --memory-id "$MEMORY_ID" \
  --namespace /actors/handler-sam/preferences/ \
  --search-criteria '{"searchQuery":"summary format"}'
```

## Listing 15

11.3 Lab: deploy to AgentCore Runtime with Memory / Cleanup. `ebook.md` lines 5245-5245.

```bash
make destroy
```
