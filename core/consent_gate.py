# core/consent_gate.py
"""Test-focused ConsentGate implementation with verify_consent compatibility and timestamping."""
from datetime import datetime, timezone
from typing import Any, Optional

class ConsentError(Exception):
    pass

class ConsentGate:
    def __init__(self, cli_consent: bool = False, *args: Any, **kwargs: Any):
        self._granted = bool(cli_consent)
        self.consent_timestamp: Optional[str] = None
        if self._granted:
            self.consent_timestamp = datetime.now(timezone.utc).isoformat()

    def grant(self):
        self._granted = True
        self.consent_timestamp = datetime.now(timezone.utc).isoformat()

    def revoke(self):
        self._granted = False
        self.consent_timestamp = None

    def is_granted(self) -> bool:
        return bool(self._granted)

    def require(self, message: str = ""):
        if not self._granted:
            raise ConsentError("consent required: " + message)

    # Compatibility alias expected by tests; record timestamp on success
    def verify_consent(self, message: str = ""):
        self.require(message)
        # record when consent was verified (if not already set)
        if not self.consent_timestamp:
            self.consent_timestamp = datetime.now(timezone.utc).isoformat()
        return None

class EnhancedConsentGate(ConsentGate):
    pass
