"""FastAPI entrypoint. Run: ``uv run uvicorn sdc.api.main:app --reload``."""

from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from sdc import __version__
from sdc.config import Settings, get_settings
from sdc.domain.models import TradeBreak, TriageResult
from sdc.triage import Classifier, build_classifier


def get_classifier(settings: Annotated[Settings, Depends(get_settings)]) -> Classifier:
    return build_classifier(settings)


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="Settlement Desk Copilot", version=__version__)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "version": __version__}

    @app.post("/api/breaks/triage", response_model=TriageResult)
    def triage(
        brk: TradeBreak, classifier: Annotated[Classifier, Depends(get_classifier)]
    ) -> TriageResult:
        return classifier.triage(brk)

    return app


app = create_app()
