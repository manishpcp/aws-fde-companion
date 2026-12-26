resource "aws_cloudwatch_event_rule" "claim_received" {
  name           = "${local.prefix}-claim-received"
  event_bus_name = aws_cloudwatch_event_bus.claims.name
  event_pattern = jsonencode({
    source      = ["meridian.legacy-claims"]
    detail-type = ["ClaimReceived"]
    detail      = { schema_version = [{ prefix = "1." }] }
  })
}
