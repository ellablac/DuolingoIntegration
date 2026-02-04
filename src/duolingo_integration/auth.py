from __future__ import annotations

"""
Authentication helpers for Duolingo web and Duolingo Schools integrations.

Provides utilities to read secrets, load session cookies, and surface bearer/CSRF
tokens required by Duolingo endpoints.
"""

import json
from pathlib import Path
from typing import Dict, Optional

import requests


def read_secrets(secrets_path: Path) -> Dict:
    """
    Read a JSON secrets file from disk.

    Args:
        secrets_path: Path to the secrets JSON file.

    Returns:
        Parsed secrets dictionary.

    Raises:
        FileNotFoundError: If the secrets file does not exist.
        json.JSONDecodeError: If the file contents are not valid JSON.
    """
    if not secrets_path.exists():
        raise FileNotFoundError(f"Secrets file not found: {secrets_path}")
    return json.loads(secrets_path.read_text(encoding="utf-8"))


def load_duolingo_web_cookies(
    session: requests.Session,
    secrets: Dict,
    domain: str = ".duolingo.com",
) -> None:
    """
    Populate a session with Duolingo web cookies from secrets.

    Expects secrets["duolingo_web_cookies"] to be a dict of cookie name -> value.

    Args:
        session: Requests session to receive cookies.
        secrets: Secrets dictionary loaded from JSON.
        domain: Cookie domain to assign.

    Raises:
        ValueError: If no duolingo_web_cookies are present.
    """
    cookies: Dict[str, str] = secrets.get("duolingo_web_cookies", {})
    if not cookies:
        raise ValueError("No duolingo_web_cookies found in secrets file")

    for name, value in cookies.items():
        if not value:
            continue
        session.cookies.set(
            name=name,
            value=value,
            domain=domain,
            path="/",
        )


def get_schools_bearer_token(secrets: Dict) -> str:
    """
    Fetch the Duolingo Schools bearer token from secrets.

    Args:
        secrets: Secrets dictionary loaded from JSON.

    Returns:
        Bearer token string.

    Raises:
        ValueError: If the token is missing or not a string.
    """
    token = secrets.get("duolingo_schools_bearer_token")
    if not token or not isinstance(token, str):
        raise ValueError("Missing duolingo_schools_bearer_token in secrets file")
    return token


def get_optional_csrf_token_from_cookies(secrets: Dict) -> Optional[str]:
    """
    Return the CSRF token from saved cookies, if present.

    Useful when an API requires an explicit 'X-CSRF-Token' header in addition
    to cookie authentication.

    Args:
        secrets: Secrets dictionary loaded from JSON.

    Returns:
        The CSRF token string if available, otherwise None.
    """
    cookies: Dict[str, str] = secrets.get("duolingo_web_cookies", {})
    token = cookies.get("csrf_token")
    return token if token else None
