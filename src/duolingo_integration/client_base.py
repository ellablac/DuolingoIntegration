from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional
import requests

from duolingo_integration.errors import DuolingoHTTPError


@dataclass(frozen=True)
class ClientConfig:
    base_url: str
    timeout_s: int = 30
    user_agent: str = "duolingo-integration/0.1"


class BaseDuolingoClient:
    """
    Shared HTTP plumbing: base_url, session, timeouts, JSON helpers.
    """

    def __init__(self, config: ClientConfig):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": self.config.user_agent,
                "Accept": "application/json",
            }
        )

    def _url(self, path: str) -> str:
        if path.startswith("http://") or path.startswith("https://"):
            return path
        return self.config.base_url.rstrip("/") + "/" + path.lstrip("/")

    def get_json(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        resp = self.session.get(
            self._url(path),
            params=params,
            timeout=self.config.timeout_s,
        )
        if not resp.ok:
            raise DuolingoHTTPError.from_response(resp)
        return resp.json()

    def post_json(self, path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        resp = self.session.post(
            self._url(path),
            json=payload,
            timeout=self.config.timeout_s,
        )
        if not resp.ok:
            raise DuolingoHTTPError.from_response(resp)
        # Some endpoints may return empty body on success; handle gracefully
        if not resp.text.strip():
            return {}
        return resp.json()
