resource "aws_s3_bucket" "evidence" {
  bucket_prefix       = "${local.name}-evidence-"
  object_lock_enabled = true
}

resource "aws_s3_bucket_object_lock_configuration" "evidence" {
  bucket = aws_s3_bucket.evidence.id
  rule {
    default_retention {
      mode = "GOVERNANCE" # lab only, see the chapter
      days = 1
    }
  }
  depends_on = [aws_s3_bucket_versioning.evidence]
}

resource "aws_iam_role_policy" "writer" {
  name = "${local.name}-writer"
  role = aws_iam_role.writer.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      { Effect = "Allow", Action = ["s3:ListBucket"],
      Resource = aws_s3_bucket.evidence.arn },
      { Effect = "Allow", Action = ["s3:PutObject", "s3:GetObject"],
      Resource = "${aws_s3_bucket.evidence.arn}/trail/*" },
      { Effect = "Allow", Action = ["kms:GenerateDataKey", "kms:Decrypt"],
      Resource = aws_kms_key.evidence.arn }
    ]
  })
}
