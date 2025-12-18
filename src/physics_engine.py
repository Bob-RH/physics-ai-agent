"""Physics engine that chooses between GitHub-hosted model and local fallback."""
from __future__ import annotations
from typing import List, Dict, Any
from .github_model import GitHubModelClient
from .local_model import search_problems_local, solve_physics_local, calculate_math_local


class PhysicsEngine:
    def __init__(self, github_client: GitHubModelClient | None = None):
        self.github = github_client or GitHubModelClient()

    def search_problems(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        return search_problems_local(query, top_k=top_k)

    def solve_physics_problem(self, problem: str) -> str:
        if self.github and self.github.available():
            try:
                solution = self.github.solve_physics_problem(problem)
                if solution:
                    return solution
            except Exception:
                pass
        return solve_physics_local(problem)

    def calculate_math(self, expression: str) -> str:
        if self.github and self.github.available():
            try:
                result = self.github.calculate_math(expression)
                if result:
                    return result
            except Exception:
                pass
        return calculate_math_local(expression)