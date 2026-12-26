resource "aws_bedrockagentcore_gateway" "claims" {
  name            = "${local.name}-claims"
  role_arn        = aws_iam_role.gateway.arn
  protocol_type   = "MCP"
  authorizer_type = "AWS_IAM"

  protocol_configuration {
    mcp {
      supported_versions = ["2025-11-25"]
    }
  }
}
