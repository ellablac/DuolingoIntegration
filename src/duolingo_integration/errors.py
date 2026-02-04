from __future__ import annotations

from dataclasses import dataclass
import requests


@dataclass
class DuolingoHTTPError(RuntimeError):
    status_code: int
    url: str
    body_snippet: str

    @classmethod
    def from_response(cls, resp: requests.Response) -> "DuolingoHTTPError":
        snippet = (resp.text or "")[:500]
        return cls(
            status_code=resp.status_code,
            url=str(resp.url),
            body_snippet=snippet,
        )

    def __str__(self) -> str:
        return f"DuolingoHTTPError({self.status_code}) for {self.url}: {self.body_snippet}"
