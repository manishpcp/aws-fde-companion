locals {
  foundation_model_id = trimprefix(var.bedrock_model_id, "us.")

  model_arns = concat(
    ["arn:${local.partition}:bedrock:${var.region}:${local.account_id}:inference-profile/${var.bedrock_model_id}"],
    [for r in var.inference_regions :
    "arn:${local.partition}:bedrock:${r}::foundation-model/${local.foundation_model_id}"]
  )
}
