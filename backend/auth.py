import hmac

class StaticTokenAuthenticator:
    def __init__(self, expected_token: str):
        if not expected_token:
            raise ValueError("expected_token must not be empty")
        self._expected_token = expected_token

    async def authenticate(self, credential: str | None) -> None:
        if credential is None or not hmac.compare_digest(credential, self._expected_token):
            raise PermissionError("Invalid credentials")
