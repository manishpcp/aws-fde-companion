# Shell commands

Chapter 4. Review the source section and prerequisites before running any command.

## Listing 02

4.3 Lab / Step 1: Open the companion project and check your tools. `ebook.md` lines 1531-1534.

```bash
cd fde-aws-04-workbench
aws --version
terraform version
python3.13 --version
```

## Listing 03

4.3 Lab / Step 2: Sign in as an administrator. `ebook.md` lines 1542-1544.

```bash
aws configure sso --profile meridian-admin
aws sso login --profile meridian-admin
aws sts get-caller-identity --profile meridian-admin
```

## Listing 04

4.3 Lab / Step 2: Sign in as an administrator. `ebook.md` lines 1552-1555.

```bash
session_arn=$(aws sts get-caller-identity --profile meridian-admin --query Arn --output text)
role_name=${session_arn%/*}
role_name=${role_name##*/}
trusted_principal_arn=$(aws iam get-role --role-name "$role_name" --query Role.Arn --output text --profile meridian-admin)
```

## Listing 05

4.3 Lab / Step 3: Configure the lab. `ebook.md` lines 1561-1568.

```bash
read -r -p 'Budget alert email: ' alert_email
cat > .env <<EOF
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=us.amazon.nova-2-lite-v1:0
ALERT_EMAIL=$alert_email
TRUSTED_PRINCIPAL_ARN=$trusted_principal_arn
MONTHLY_BUDGET_USD=50
EOF
```

## Listing 10

4.3 Lab / Step 5: Deploy. `ebook.md` lines 1678-1680.

```bash
export AWS_PROFILE=meridian-admin
make setup
make deploy
```

## Listing 11

4.3 Lab / Step 6: Create the developer profile. `ebook.md` lines 1692-1695.

```bash
developer_role_arn=$(terraform -chdir=terraform output -raw developer_role_arn)
aws configure set role_arn "$developer_role_arn" --profile meridian-ch04
aws configure set source_profile meridian-admin --profile meridian-ch04
aws configure set region us-east-1 --profile meridian-ch04
```

## Listing 12

4.3 Lab / Step 6: Create the developer profile. `ebook.md` lines 1701-1701.

```bash
aws sts get-caller-identity --profile meridian-ch04
```

## Listing 13

4.3 Lab / Step 7: Test the ceiling. `ebook.md` lines 1709-1711.

```bash
aws ec2 describe-vpcs --region us-east-1 --profile meridian-ch04
aws ec2 describe-vpcs --region ap-south-1 --profile meridian-ch04
aws s3api list-buckets --profile meridian-ch04
```

## Listing 14

4.3 Lab / Step 8: Set up Kiro. `ebook.md` lines 1721-1722.

```bash
curl -fsSL https://cli.kiro.dev/install | bash
kiro-cli login
```

## Listing 18

4.3 Lab / Step 9: Finish the check script with Kiro. `ebook.md` lines 1770-1770.

```bash
make test CHECK_DIR=starter
```

## Listing 19

4.3 Lab / Step 10: Run the check as the developer. `ebook.md` lines 1776-1776.

```bash
AWS_PROFILE=meridian-ch04 make demo
```

## Listing 21

4.3 Lab / Step 10: Run the check as the developer. `ebook.md` lines 1804-1806.

```bash
export AWS_PROFILE=meridian-admin
aws sso login --profile meridian-admin
make destroy
```
