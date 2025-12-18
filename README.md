# Physics AI Agent (Console)

Lightweight interactive console application that uses a GitHub-hosted model (if configured) to support physics problems and higher math features like matrices, integration, and calculations. Falls back to local symbolic math (SymPy) when no remote model is configured.

Quick start

1. Create and activate a virtual environment (optional but recommended).

```pwsh
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and set `GITHUB_MODEL_ENDPOINT` and `GITHUB_API_TOKEN` if you want to use a GitHub-hosted model.

3. Run the CLI:

```pwsh
python -m src.cli
```

Environment variables

- `GITHUB_MODEL_ENDPOINT` — full URL to the GitHub-hosted model inference endpoint (optional).
- `GITHUB_API_TOKEN` — token to authenticate with the GitHub model endpoint (optional).

Files

- `src/` — application source
- `data/physics_problems.json` — sample physics problems
- `.env.example` — example env file

Notes

This is a starter app. The GitHub model client is a thin wrapper that POSTs requests to your configured endpoint; adapt the request/response handling to match your chosen model's API shape.