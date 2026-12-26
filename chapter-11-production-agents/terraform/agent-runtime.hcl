resource "aws_bedrockagentcore_agent_runtime" "claims" {
  agent_runtime_name = "meridian_dev_ch11_agent"
  role_arn           = aws_iam_role.runtime.arn

  agent_runtime_artifact {
    code_configuration {
      entry_point = ["main.py"]
      runtime     = "PYTHON_3_13"
      code {
        s3 {
          bucket = aws_s3_bucket.code.id
          prefix = aws_s3_object.code.key
        }
      }
    }
  }

  network_configuration {
    network_mode = "PUBLIC"
  }

  lifecycle_configuration {
    idle_runtime_session_timeout = 300
    max_lifetime                 = 3600
  }

  environment_variables = {
    APP_REGION = var.region
    MODEL_ID   = var.model_id
    MEMORY_ID  = aws_bedrockagentcore_memory.claims.id
    TABLE_NAME = aws_dynamodb_table.decisions.name
  }

  depends_on = [aws_iam_role_policy.runtime]
}
