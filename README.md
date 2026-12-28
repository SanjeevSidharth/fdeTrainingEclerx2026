# Settlement Desk Copilot (SDC)

An AI copilot that helps Northbridge Securities' (fictional) settlement operations analysts
clear **trade breaks** faster, without adding risk. Built sprint by sprint in the FDE
Capability Program. The brief is in `docs/Evolving_Project_Settlement_Desk_Copilot.pdf`.

## Team & roles

| Member | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
|---|---|---|---|---|
| M1 | Client Lead | | | |
| M2 | Solution Architect | | | |
| M3 | AI Builder | | | |
| M4 | Platform & DevOps | | | |
| M5 | Trust & Eval | | | |

Nobody holds the same role twice. Every merge is reviewed by someone in a different role.

## Layout

```
backend/            Python (uv, FastAPI, ruff, pytest)
  src/sdc/
    api/            FastAPI app (/api/health, /api/breaks/triage)
    domain/         Shared Pydantic models (BreakType, TradeBreak, TriageResult)
    llm/            Bedrock Converse wrapper
    triage.py       Rule-based baseline + Bedrock structured triage (2.1)
    agent/          LangGraph state, nodes, graph with approval interrupt (2.6, 2.8)
    rag/            KB ingest + retriever (2.3)
    mcp_servers/    trade_lookup, ssi_lookup read-only MCP servers (2.7)
    integrations/   Settlement Core batch-file integration (3.4)
    guardrails/     Redaction + guardrail config (3.7)
    observability/  Langfuse setup (4.3)
  tests/
frontend/           React + TypeScript (Vite, Vitest, Testing Library, ESLint, Prettier)
docs/               01-discovery … 07-runbook, role-logs
data/               Synthetic data pack (git-ignored except samples)
evals/              golden_set.jsonl, run_evals.py
infra/              CDK or Terraform
.github/workflows/  CI: lint, test, build, eval gate
```

## Quick start

Prereqs: `uv`, Node 22+.

```bash
make install
make dev-backend      # http://localhost:8000/docs
make dev-frontend     # http://localhost:5173 (proxies /api to :8000)
make test
make lint
make eval
```

The backend defaults to the offline rule-based classifier (`SDC_CLASSIFIER=rules`), so
everything runs without AWS credentials. Set `SDC_CLASSIFIER=bedrock` to use the Converse API.

## Conventions

- Small PRs, one per increment, reviewed by someone in a different role.
- Disclose AI-assisted commits in the PR description; the author must be able to explain every line.
- No real client data, no secrets in the repo, no model keys in notebooks or logs.
- Every PR that changes prompts or retrieval runs the offline eval before merging (Sprint 4 gate).

<!-- git push test: 2026-12-28T07:12Z -->
