      {
        Sid      = "UseProfile"
        Effect   = "Allow"
        Action   = ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"]
        Resource = local.profile_arn
      },
      {
        Sid      = "UseModelOnlyThroughProfile"
        Effect   = "Allow"
        Action   = ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"]
        Resource = [for r in local.model_regions : "arn:aws:bedrock:${r}::foundation-model/${local.base_model}"]
        Condition = {
          StringEquals = { "bedrock:InferenceProfileArn" = local.profile_arn }
        }
      },
