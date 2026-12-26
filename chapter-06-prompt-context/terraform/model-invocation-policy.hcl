resource "aws_iam_policy" "invoke" {
  name = "meridian-dev-ch06-invoke"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = "bedrock:InvokeModel"
      Resource = concat(local.profiles, local.models)
    }]
  })
}
