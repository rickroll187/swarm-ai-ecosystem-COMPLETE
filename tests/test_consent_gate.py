"""Test consent gating."""
import pytest
from core.consent_gate import ConsentGate, ConsentError

def test_consent_required():
    gate = ConsentGate(cli_consent=False)
    with pytest.raises(ConsentError):
        gate.verify_consent("test")

def test_consent_granted():
    gate = ConsentGate(cli_consent=True)
    gate.verify_consent("test")
    assert gate.consent_timestamp is not None
