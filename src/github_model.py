"""Thin GitHub-hosted model client for physics and math.

This module provides a minimal wrapper to call a GitHub-hosted model endpoint.
The exact request/response format depends on your model; adapt as needed.
"""
from __future__ import annotations
import os
import requests
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv

load_dotenv()

GITHUB_MODEL_ENDPOINT = os.getenv("GITHUB_MODEL_ENDPOINT")
GITHUB_API_TOKEN = os.getenv("GITHUB_API_TOKEN")


class GitHubModelClient:
    def __init__(self, endpoint: Optional[str] = None, token: Optional[str] = None):
        self.endpoint = endpoint or GITHUB_MODEL_ENDPOINT
        self.token = token or GITHUB_API_TOKEN

    def available(self) -> bool:
        return bool(self.endpoint)

    def _post(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        if not self.endpoint:
            raise RuntimeError("No GitHub model endpoint configured")
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        resp = requests.post(self.endpoint, json=payload, headers=headers, timeout=30)
        resp.raise_for_status()
        return resp.json()

    def solve_physics_problem(self, problem: str) -> str:
        """Ask the remote model to solve a physics problem."""
        payload = {"inputs": problem, "task": "solve_physics"}
        data = self._post(payload)
        # Adapt this to the shape your model returns
        return data.get("solution") or "No solution provided"

    def calculate_math(self, expression: str) -> str:
        """Ask the remote model to calculate a math expression."""
        payload = {"inputs": expression, "task": "calculate_math"}
        data = self._post(payload)
        return data.get("result") or "No result provided"