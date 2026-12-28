"""Thin wrapper around the Bedrock Converse API.

Sprint 1 (1.0): first Converse call. Sprint 2 (2.1): structured JSON + token/cost logging.
"""

import logging
from dataclasses import dataclass
from typing import Any

import boto3

from sdc.config import Settings

logger = logging.getLogger(__name__)


@dataclass
class ConverseResponse:
    text: str
    input_tokens: int
    output_tokens: int


class BedrockClient:
    def __init__(self, settings: Settings, client: Any | None = None) -> None:
        self._settings = settings
        self._client = client or boto3.client("bedrock-runtime", region_name=settings.aws_region)

    def converse(self, prompt: str, system: str | None = None) -> ConverseResponse:
        kwargs: dict[str, Any] = {
            "modelId": self._settings.bedrock_model_id,
            "messages": [{"role": "user", "content": [{"text": prompt}]}],
            "inferenceConfig": {"maxTokens": self._settings.bedrock_max_tokens, "temperature": 0},
        }
        if system:
            kwargs["system"] = [{"text": system}]

        resp = self._client.converse(**kwargs)
        usage = resp.get("usage", {})
        result = ConverseResponse(
            text=resp["output"]["message"]["content"][0]["text"],
            input_tokens=usage.get("inputTokens", 0),
            output_tokens=usage.get("outputTokens", 0),
        )
        # Never log prompt/response bodies: they may contain account numbers.
        logger.info("converse tokens in=%d out=%d", result.input_tokens, result.output_tokens)
        return result
