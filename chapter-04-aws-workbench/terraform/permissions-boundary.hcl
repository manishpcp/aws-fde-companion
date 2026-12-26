data "aws_iam_policy_document" "boundary" {
  statement {
    sid       = "InvokeApprovedModel"
    actions   = ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"]
    resources = local.model_arns
  }

  statement {
    sid       = "ExploreNetworkInAllowedRegions"
    actions   = ["ec2:Describe*"]
    resources = ["*"]

    condition {
      test     = "StringEquals"
      variable = "aws:RequestedRegion"
      values   = [var.region]
    }
  }

  statement {
    sid       = "ViewOwnGuardrails"
    actions   = ["budgets:ViewBudget", "iam:GetRole", "iam:ListAttachedRolePolicies"]
    resources = [local.budget_arn, local.developer_role_arn]
  }
}
