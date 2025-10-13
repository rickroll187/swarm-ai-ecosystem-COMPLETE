"""SwarmAI Ecosystem Core Modules."""
__version__ = "3.0.0"
from core.consent_gate import EnhancedConsentGate, ConsentError
from core.swarm_director import EnhancedSwarmDirector
__all__ = ['EnhancedConsentGate', 'ConsentError', 'EnhancedSwarmDirector']
