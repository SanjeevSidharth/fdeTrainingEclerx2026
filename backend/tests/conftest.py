import pytest
from fastapi.testclient import TestClient

from sdc.api.main import create_app
from sdc.domain.models import TradeBreak


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app())


@pytest.fixture
def ssi_break() -> TradeBreak:
    return TradeBreak(
        break_id="BRK-001",
        trade_id="TRD-1001",
        counterparty="Acme Custody",
        description="Counterparty SSI differs: custodian account does not match our record.",
    )
