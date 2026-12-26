def verify_user(token, issuer, user_client_id, cognito):
    """Return {'sub', 'groups'} for a live token from our app, otherwise None."""
    try:
        cognito.get_user(AccessToken=token)  # Cognito checks signature, expiry, revocation
    except ClientError:
        return None
    body = token.split(".")[1]
    claims = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
    # A genuine token from another user pool or app must not pass.
    if (claims.get("iss"), claims.get("client_id")) != (issuer, user_client_id):
        return None
    return {"sub": claims["sub"], "groups": claims.get("cognito:groups", [])}
