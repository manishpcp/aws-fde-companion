def emit(**metrics):
    """Publish metrics with the CloudWatch embedded metric format."""
    definitions = [{"Name": name} for name in metrics]
    print(json.dumps({
        "_aws": {
            "Timestamp": int(time.time() * 1000),
            "CloudWatchMetrics": [{
                "Namespace": NAMESPACE,
                "Dimensions": [["Service"]],
                "Metrics": definitions,
            }],
        },
        "Service": SERVICE,
        **metrics,
    }))
