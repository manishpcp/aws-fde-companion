resource "aws_bedrock_inference_profile" "claims" {
  for_each = local.sources
  name     = "meridian-dev-ch20-${each.key}"
  model_source {
    copy_from = "${local.arn}:${var.region}:${local.account}:inference-profile/${each.value}"
  }
}
