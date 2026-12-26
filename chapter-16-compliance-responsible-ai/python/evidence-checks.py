def object_lock(s3, bucket):
    cfg = s3.get_object_lock_configuration(Bucket=bucket)
    return cfg["ObjectLockConfiguration"]["ObjectLockEnabled"] == "Enabled"


def public_blocked(s3, bucket):
    cfg = s3.get_public_access_block(Bucket=bucket)
    return all(cfg["PublicAccessBlockConfiguration"].values())


def kms_encrypted(s3, bucket):
    cfg = s3.get_bucket_encryption(Bucket=bucket)
    rule = cfg["ServerSideEncryptionConfiguration"]["Rules"][0]
    return rule["ApplyServerSideEncryptionByDefault"]["SSEAlgorithm"] == "aws:kms"


def trail_intact(s3, bucket):
    return not verify(s3, bucket)


def agent_limits(s3, bucket):
    for amount, decision in ((60_000, "approved"), (100, "rejected")):
        try:
            check_authority({"amount_inr": amount}, decision, "agent")
            return False
        except PermissionError:
            pass
    return True


CHECKS = {f.__name__: f for f in (
    object_lock, public_blocked, kms_encrypted, trail_intact, agent_limits)}


def status(risk, s3, bucket):
    if not risk["checks"]:
        return "manual evidence needed"
    failed = [c for c in risk["checks"] if not CHECKS[c](s3, bucket)]
    return f"FAILED: {', '.join(failed)}" if failed else "checks passed"
