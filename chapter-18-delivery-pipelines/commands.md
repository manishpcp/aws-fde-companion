# Shell commands

Chapter 18. Review the source section and prerequisites before running any command.

## Listing 03

18.3 Lab. `ebook.md` lines 8582-8584.

```bash
cd fde-aws-18-delivery-pipelines
cp .env.example .env
make setup
```

## Listing 04

18.3 Lab. `ebook.md` lines 8590-8590.

```bash
make test
```

## Listing 07

18.3 Lab. `ebook.md` lines 8638-8638.

```bash
make deploy
```

## Listing 09

18.3 Lab. `ebook.md` lines 8657-8660.

```bash
aws lambda invoke --function-name meridian-dev-ch18-agent --qualifier live \
  --cli-binary-format raw-in-base64-out \
  --payload '{"claim_id":"MF-CLM-000001"}' out.json
cat out.json
```

## Listing 11

18.3 Lab. `ebook.md` lines 8674-8674.

```bash
make demo PROMPT=v2
```

## Listing 14

18.3 Lab. `ebook.md` lines 8701-8701.

```bash
make demo PROMPT=v3
```

## Listing 18

18.3 Lab. `ebook.md` lines 8766-8769.

```bash
aws lambda list-versions-by-function --function-name meridian-dev-ch18-agent \
  --query 'Versions[].[Version,Description]' --output table
aws lambda update-alias --function-name meridian-dev-ch18-agent --name live \
  --function-version 1 --routing-config 'AdditionalVersionWeights={}'
```

## Listing 20

18.3 Lab. `ebook.md` lines 8831-8831.

```bash
make destroy
```
