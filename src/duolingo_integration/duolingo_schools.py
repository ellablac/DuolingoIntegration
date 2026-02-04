from __future__ import annotations

from pathlib import Path

from duolingo_integration.client_base import BaseDuolingoClient, ClientConfig
from duolingo_integration.auth import read_secrets, get_schools_bearer_token


class DuolingoSchoolsClient(BaseDuolingoClient):
    """
    Client for https://schools.duolingo.com that uses Bearer token auth.
    Token is read from duolingo_secrets.json.
    """

    def __init__(self, secrets_path: Path):
        super().__init__(ClientConfig(base_url="https://schools.duolingo.com"))
        secrets = read_secrets(secrets_path)
        token = get_schools_bearer_token(secrets)

        self.session.headers.update(
            {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )
