from sdc.guardrails.redact import redact


def test_redacts_account_numbers():
    out = redact("Pay to account 123456789012 at custodian")
    assert "123456789012" not in out
    assert "[REDACTED]" in out


def test_redacts_iban():
    assert "GB29NWBK60161331926819" not in redact("IBAN GB29NWBK60161331926819")


def test_leaves_short_numbers():
    assert redact("Trade qty 500") == "Trade qty 500"
