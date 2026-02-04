from __future__ import annotations

from pathlib import Path

from duolingo_integration.client_base import BaseDuolingoClient, ClientConfig
from duolingo_integration.auth import read_secrets, load_duolingo_web_cookies, get_optional_csrf_token_from_cookies


class DuolingoWebClient(BaseDuolingoClient):
    """
    Client for https://www.duolingo.com that uses minimal cookies (jwt_token/csrf_token/etc.)
    from duolingo_secrets.json.
    """

    def __init__(self, secrets):
        super().__init__(ClientConfig(base_url="https://www.duolingo.com"))
        load_duolingo_web_cookies(self.session, secrets)

        # Optional: some setups benefit from explicitly sending CSRF token header.
        csrf = get_optional_csrf_token_from_cookies(secrets)
        if csrf:
            # Harmless on GET; may help if Duolingo tightens behavior.
            self.session.headers.setdefault("X-CSRF-Token", csrf)
