class DelegatedIdentity:
    def __init__(self, client, user_token, workload_name, provider_name):
        self._client = client  # boto3 "bedrock-agentcore" client
        self._user_token = user_token
        self._workload_name = workload_name
        self._provider_name = provider_name

    def headers(self, scope):
        """Return request headers carrying both identities, for one scope."""
        workload_token = self._client.get_workload_access_token_for_jwt(
            workloadName=self._workload_name,
            userToken=self._user_token,
        )["workloadAccessToken"]
        agent_token = self._client.get_resource_oauth2_token(
            workloadIdentityToken=workload_token,
            resourceCredentialProviderName=self._provider_name,
            scopes=[scope],
            oauth2Flow="M2M",
        )["accessToken"]
        return {
            "Authorization": f"Bearer {agent_token}",
            "X-User-Token": self._user_token,
        }
