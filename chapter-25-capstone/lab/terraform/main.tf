terraform {
  required_version = "~> 1.17.0"
  required_providers {
    aws     = { source = "hashicorp/aws", version = "6.75.0" }
    archive = { source = "hashicorp/archive", version = "~> 2.7" }
  }
}

provider "aws" {
  region = var.region
  default_tags {
    tags = { Project = "fde-aws-book", Chapter = "ch25" }
  }
}

variable "region" { type = string }
variable "model_id" { type = string }      # inference profile ID
variable "base_model_id" { type = string } # foundation model ID

data "aws_caller_identity" "me" {}

locals {
  name = "meridian-dev-ch25"
}

resource "aws_dynamodb_table" "decisions" {
  name         = "${local.name}-decisions"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "return_id"
  attribute {
    name = "return_id"
    type = "S"
  }
}

resource "aws_bedrock_guardrail" "input" {
  name                      = "${local.name}-input"
  blocked_input_messaging   = "Blocked."
  blocked_outputs_messaging = "Blocked."
  content_policy_config {
    filters_config {
      type            = "PROMPT_ATTACK"
      input_strength  = "HIGH"
      output_strength = "NONE"
    }
  }
}

resource "aws_bedrock_guardrail_version" "input" {
  guardrail_arn = aws_bedrock_guardrail.input.guardrail_arn
}

resource "aws_cloudwatch_log_group" "agent" {
  name              = "/aws/lambda/${local.name}-agent"
  retention_in_days = 7
}

resource "aws_iam_role" "agent" {
  name = "${local.name}-agent"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Action    = "sts:AssumeRole"
      Principal = { Service = "lambda.amazonaws.com" }
    }]
  })
}

resource "aws_iam_role_policy" "agent" {
  name = "${local.name}-agent"
  role = aws_iam_role.agent.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = "bedrock:InvokeModel"
        Resource = [
          "arn:aws:bedrock:${var.region}:${data.aws_caller_identity.me.account_id}:inference-profile/${var.model_id}",
          "arn:aws:bedrock:*::foundation-model/${var.base_model_id}",
        ]
      },
      {
        Effect   = "Allow"
        Action   = "bedrock:ApplyGuardrail"
        Resource = aws_bedrock_guardrail.input.guardrail_arn
      },
      {
        Effect   = "Allow"
        Action   = ["dynamodb:GetItem", "dynamodb:PutItem"]
        Resource = aws_dynamodb_table.decisions.arn
      },
      {
        Effect   = "Allow"
        Action   = ["logs:CreateLogStream", "logs:PutLogEvents"]
        Resource = "${aws_cloudwatch_log_group.agent.arn}:*"
      },
    ]
  })
}

data "archive_file" "agent" {
  type        = "zip"
  source_dir  = "${path.module}/../build"
  output_path = "${path.module}/agent.zip"
}

resource "aws_lambda_function" "agent" {
  function_name    = "${local.name}-agent"
  role             = aws_iam_role.agent.arn
  runtime          = "python3.13"
  handler          = "handler.handler"
  filename         = data.archive_file.agent.output_path
  source_code_hash = data.archive_file.agent.output_base64sha256
  timeout          = 60
  memory_size      = 512
  environment {
    variables = {
      MODEL_ID          = var.model_id
      TABLE_NAME        = aws_dynamodb_table.decisions.name
      GUARDRAIL_ID      = aws_bedrock_guardrail.input.guardrail_id
      GUARDRAIL_VERSION = aws_bedrock_guardrail_version.input.version
    }
  }
  depends_on = [aws_cloudwatch_log_group.agent, aws_iam_role_policy.agent]
}

resource "aws_cloudwatch_metric_alarm" "errors" {
  alarm_name          = "${local.name}-errors"
  namespace           = "AWS/Lambda"
  metric_name         = "Errors"
  dimensions          = { FunctionName = aws_lambda_function.agent.function_name }
  statistic           = "Sum"
  period              = 300
  evaluation_periods  = 1
  threshold           = 1
  comparison_operator = "GreaterThanOrEqualToThreshold"
  treat_missing_data  = "notBreaching"
}

output "function_name" { value = aws_lambda_function.agent.function_name }
