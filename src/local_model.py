"""Local fallback heuristics for physics problems and math calculations using SymPy."""
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import List, Dict, Any
from sympy import symbols, integrate, diff, solve, Matrix, sympify, pprint

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "physics_problems.json"


def load_problems() -> List[Dict[str, Any]]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def search_problems_local(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    problems = load_problems()
    q = query.lower()
    scored = []
    for p in problems:
        score = 0
        if q in p.get("problem", "").lower():
            score += 5
        if score > 0:
            scored.append((score, p))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in scored][:top_k]


def solve_physics_local(problem: str) -> str:
    # Enhanced heuristics for common physics problems with calculation
    problem = problem.lower()
    import re
    numbers = re.findall(r'\d+\.?\d*', problem)
    if "force" in problem and "mass" in problem and ("acceleration" in problem or "accelerate" in problem) and len(numbers) >= 2:
        try:
            m = float(numbers[0])
            a = float(numbers[1])
            f = m * a
            return f"F = m * a = {m} * {a} = {f} N"
        except:
            pass
    if "force" in problem and "mass" in problem and ("acceleration" in problem or "accelerate" in problem):
        return "F = m * a (Newton's second law)"
    elif "energy" in problem:
        return "E = m * c^2 or kinetic energy = 1/2 m v^2"
    else:
        return "Unable to solve with local heuristics. Provide more details."


def calculate_math_local(expression: str) -> str:
    try:
        expr = sympify(expression)
        if "integrate" in expression.lower():
            # Assume integrate x^2 dx
            x = symbols('x')
            result = integrate(expr, x)
        elif "differentiate" in expression.lower() or "diff" in expression.lower():
            x = symbols('x')
            result = diff(expr, x)
        elif "solve" in expression.lower():
            x = symbols('x')
            result = solve(expr, x)
        elif "matrix" in expression.lower():
            # Placeholder for matrix operations
            result = "Matrix operations supported via SymPy"
        else:
            # For simple expressions, evaluate numerically
            result = expr.evalf()
        return str(result)
    except Exception as e:
        return f"Error in calculation: {str(e)}"