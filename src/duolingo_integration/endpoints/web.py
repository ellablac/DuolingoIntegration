# src/duolingo_integration/endpoints/web.py

from __future__ import annotations
from typing import Any, Dict

from duolingo_integration.client_base import BaseDuolingoClient

def get_user_profile(
    client: BaseDuolingoClient,
    username: str,
) -> Dict[str, Any]:
    """
    Fetch a user's public/profile JSON from Duolingo Web.

    Endpoint:
      GET https://www.duolingo.com/users/<username>

    Auth:
      - Uses browser cookies (no Bearer token)
    """
    return client.get_json(f"/users/{username}")