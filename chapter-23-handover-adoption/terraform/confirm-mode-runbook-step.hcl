      {
        name   = "confirmMode"
        action = "aws:assertAwsResourceProperty"
        inputs = {
          Service          = "ssm"
          Api              = "GetParameter"
          Name             = aws_ssm_parameter.mode.name
          PropertySelector = "$.Parameter.Value"
          DesiredValues    = [each.value]
        }
      }
