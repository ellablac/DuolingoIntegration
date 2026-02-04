from __future__ import annotations

from typing import Any, Dict
from duolingo_integration.client_base import BaseDuolingoClient


def create_assignments(client: BaseDuolingoClient, payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    POST https://schools.duolingo.com/api/2/observers/create_assignments

    payload example:
      {
        "classrooms": [
          {
            "classroom_id": 8713402,
            "due_date": "2026-12-31",
            "due_hour": 23,
            "due_mins": 59,
            "start_date": "2026-02-02",
            "start_hour": 23,
            "start_mins": 30,
            "xp_goal": 10,
            "unit_index": 4
          }
        ]
      }
    """
    return client.post_json("/api/2/observers/create_assignments", payload=payload)
