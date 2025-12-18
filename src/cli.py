"""Interactive console CLI for the Physics AI Agent."""
from __future__ import annotations
import sys
import json
from pathlib import Path
from typing import List

from .physics_engine import PhysicsEngine
from .github_model import GitHubModelClient


def print_problem(p: dict) -> None:
    print(f"[{p.get('id')}] {p.get('problem')}")
    print(f"Solution: {p.get('solution')}")


def repl():
    client = GitHubModelClient()
    engine = PhysicsEngine(client)
    print("Physics AI Agent — interactive console")
    print("Type 'help' for commands")
    while True:
        try:
            cmd = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            return
        if not cmd:
            continue
        parts = cmd.split(maxsplit=1)
        op = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""
        if op in ("q", "quit", "exit"):
            print("Bye")
            return
        if op in ("h", "help"):
            print("Commands:")
            print("  solve <physics problem or id> — solve a physics problem or by id")
            print("  calc <math expression>       — calculate math (e.g., integrate x^2, differentiate x^3)")
            print("  search <query>               — search sample problems")
            print("  show <id>                    — show problem from local data by id")
            print("  list                         — list local problems")
            print("  quit                         — exit")
            continue
        if op == "solve":
            if not arg:
                print("Provide a physics problem or problem id")
                continue
            # Check if arg is a number (id)
            try:
                pid = int(arg.strip())
                # Load problem by id
                data_file = Path(__file__).resolve().parents[1] / "data" / "physics_problems.json"
                data = json.loads(data_file.read_text(encoding="utf-8"))
                found = None
                for p in data:
                    if p.get("id") == pid:
                        found = p
                        break
                if not found:
                    print("Problem not found")
                    continue
                problem_text = found.get("problem")
            except ValueError:
                # Not a number, treat as problem text
                problem_text = arg
            solution = engine.solve_physics_problem(problem_text)
            print(f"Solution: {solution}")
            continue
        if op == "calc":
            if not arg:
                print("Provide a math expression")
                continue
            result = engine.calculate_math(arg)
            print(f"Result: {result}")
            continue
        if op == "search":
            if not arg:
                print("Provide a search query")
                continue
            results = engine.search_problems(arg, top_k=10)
            if not results:
                print("No results")
                continue
            for r in results:
                print(f"[{r.get('id')}] {r.get('problem')}")
            continue
        if op == "list":
            # list local problems
            data_file = Path(__file__).resolve().parents[1] / "data" / "physics_problems.json"
            if not data_file.exists():
                print("No local problems found")
                continue
            data = json.loads(data_file.read_text(encoding="utf-8"))
            for p in data:
                print(f"[{p.get('id')}] {p.get('problem')}")
            continue
        if op == "show":
            if not arg:
                print("Provide problem id")
                continue
            try:
                pid = int(arg.strip())
            except ValueError:
                print("Invalid id")
                continue
            data_file = Path(__file__).resolve().parents[1] / "data" / "physics_problems.json"
            data = json.loads(data_file.read_text(encoding="utf-8"))
            found = None
            for p in data:
                if p.get("id") == pid:
                    found = p
                    break
            if not found:
                print("Problem not found")
            else:
                print_problem(found)
            continue
        print("Unknown command. Type 'help' for commands.")


if __name__ == "__main__":
    repl()