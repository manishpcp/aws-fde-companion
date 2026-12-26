data "aws_iam_policy_document" "agent" {
  statement {
    sid       = "SwapUserTokenForWorkloadToken"
    actions   = ["bedrock-agentcore:GetWorkloadAccessTokenForJWT"]
    resources = local.identity_arns
  }
  statement {
    sid       = "FetchAgentToken"
    actions   = ["bedrock-agentcore:GetResourceOauth2Token"]
    resources = concat(local.identity_arns, local.vault_arns)
  }
  statement {
    sid       = "ReadOneClientSecret"
    actions   = ["secretsmanager:GetSecretValue"]
    resources = [aws_bedrockagentcore_oauth2_credential_provider.agent.client_secret_arn[0].secret_arn]
  }
}
