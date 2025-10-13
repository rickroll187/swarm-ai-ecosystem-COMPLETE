"""Core module tests"""
import pytest
from core.consent_gate import EnhancedConsentGate, ConsentError
from core.swarm_director import EnhancedSwarmDirector

def test_consent_gate():
    gate = EnhancedConsentGate(cli_consent=True)
    gate.verify_consent("test")
    assert gate.consent_timestamp is not None

def test_consent_error():
    gate = EnhancedConsentGate(cli_consent=False)
    with pytest.raises(ConsentError):
        gate.verify_consent("test")

@pytest.mark.asyncio
async def test_swarm_director():
    director = EnhancedSwarmDirector(consent=True, mode="dryrun")
    results = await director.run_audit("test")
    assert results["status"] == "completed"
