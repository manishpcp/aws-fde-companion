resource "aws_bedrock_inference_profile" "candidate" {
  for_each = var.candidates

  name = "meridian-dev-ch05-${each.key}"

  model_source {
    copy_from = local.system_profile_arns[each.key]
  }
}
