def emit(errors: int, overrides: int) -> None:
    """CloudWatch embedded metric format. No claim text or names (POL-05)."""
    print(json.dumps({
        "_aws": {"Timestamp": int(time.time() * 1000), "CloudWatchMetrics": [{
            "Namespace": "Meridian/Claims", "Dimensions": [["FunctionVersion"]],
            "Metrics": [{"Name": n, "Unit": "Count"} for n in ("Requests", "Errors", "Overrides")],
        }]},
        "FunctionVersion": os.environ["AWS_LAMBDA_FUNCTION_VERSION"],
        "Requests": 1, "Errors": errors, "Overrides": overrides,
    }))
