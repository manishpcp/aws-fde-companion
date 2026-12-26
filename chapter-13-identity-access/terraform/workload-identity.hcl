resource "aws_bedrockagentcore_workload_identity" "agent" {
  name = "meridian-dev-ch13-claims-agent"
}

resource "aws_bedrockagentcore_oauth2_credential_provider" "agent" {
  name                       = "meridian-dev-ch13-cognito-m2m"
  credential_provider_vendor = "CustomOauth2"

  oauth2_provider_config {
    custom_oauth2_provider_config {
      client_id_wo                  = aws_cognito_user_pool_client.agent.id
      client_secret_wo              = aws_cognito_user_pool_client.agent.client_secret
      client_credentials_wo_version = 1

      oauth_discovery {
        discovery_url = "https://${aws_cognito_user_pool.this.endpoint}/.well-known/openid-configuration"
      }
    }
  }
}
