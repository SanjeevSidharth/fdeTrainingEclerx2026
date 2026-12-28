"""Retrieve cited SOP passages from a Bedrock Knowledge Base."""

from dataclasses import dataclass
from typing import Any

import boto3

from sdc.config import Settings


@dataclass
class Passage:
    text: str
    source: str
    score: float


class KnowledgeBaseRetriever:
    def __init__(self, settings: Settings, client: Any | None = None) -> None:
        if not settings.knowledge_base_id:
            raise ValueError("SDC_KNOWLEDGE_BASE_ID is not set")
        self._kb_id = settings.knowledge_base_id
        self._client = client or boto3.client(
            "bedrock-agent-runtime", region_name=settings.aws_region
        )

    def retrieve(self, query: str, top_k: int = 4) -> list[Passage]:
        resp = self._client.retrieve(
            knowledgeBaseId=self._kb_id,
            retrievalQuery={"text": query},
            retrievalConfiguration={"vectorSearchConfiguration": {"numberOfResults": top_k}},
        )
        return [
            Passage(
                text=r["content"]["text"],
                source=r.get("location", {}).get("s3Location", {}).get("uri", "unknown"),
                score=r.get("score", 0.0),
            )
            for r in resp.get("retrievalResults", [])
        ]
