resource "aws_apigatewayv2_authorizer" "agent" {
  api_id           = aws_apigatewayv2_api.this.id
  name             = "meridian-dev-ch13-agent-jwt"
  authorizer_type  = "JWT"
  identity_sources = ["$request.header.Authorization"]

  jwt_configuration {
    issuer   = "https://${aws_cognito_user_pool.this.endpoint}"
    audience = [aws_cognito_user_pool_client.agent.id]
  }
}

resource "aws_apigatewayv2_route" "decision" {
  api_id               = aws_apigatewayv2_api.this.id
  route_key            = "POST /claims/{claim_id}/decision"
  target               = "integrations/${aws_apigatewayv2_integration.claims.id}"
  authorization_type   = "JWT"
  authorizer_id        = aws_apigatewayv2_authorizer.agent.id
  authorization_scopes = ["claims/decide"]
}
