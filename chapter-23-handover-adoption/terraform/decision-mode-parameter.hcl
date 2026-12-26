resource "aws_ssm_parameter" "mode" {
  name  = "/${local.name}/decision-mode"
  type  = "String"
  value = "auto"
  lifecycle {
    ignore_changes = [value, description] # runbooks own these, not Terraform
  }
}
