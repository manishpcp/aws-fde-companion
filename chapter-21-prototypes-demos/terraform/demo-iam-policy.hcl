data "aws_iam_policy_document" "demo" {
  statement {
    actions   = ["dynamodb:GetItem", "dynamodb:PutItem", "dynamodb:DeleteItem"]
    resources = [aws_dynamodb_table.decisions.arn]
  }
  statement {
    actions   = ["bedrock:InvokeModel"]
    resources = [local.profile_arn]
  }
  statement {
    actions   = ["bedrock:InvokeModel"]
    resources = local.model_arns
    condition {
      test     = "StringEquals"
      variable = "bedrock:InferenceProfileArn"
      values   = [local.profile_arn]
    }
  }
}
