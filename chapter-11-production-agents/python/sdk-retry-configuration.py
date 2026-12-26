# No automatic retries: a retried invocation would run the agent twice.
client = boto3.client("bedrock-agentcore", region_name=region,
                      config=Config(read_timeout=300, retries={"total_max_attempts": 1}))
