# sdc backend

Python service for the Settlement Desk Copilot.

```bash
uv sync                          # install runtime + dev deps
uv run uvicorn sdc.api.main:app --reload --port 8000
uv run pytest                    # tests
uv run ruff check . && uv run ruff format --check .
```

Optional extras as the project evolves:

```bash
uv sync --extra agent            # LangGraph + MCP (Sprint 2)
uv sync --extra observability    # Langfuse (Sprint 4)
```

Config is read from environment variables prefixed `SDC_` (see `../.env.example`).
