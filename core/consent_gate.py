"""Enhanced Consent System with GDPR compliance."""
import os
from datetime import datetime, timezone
from typing import Optional, List, Dict
import logging
import json
from enum import Enum
from pathlib import Path

logger = logging.getLogger(__name__)


class ConsentLevel(Enum):
    """Consent authorization levels."""
    NONE = 0
    READ_ONLY = 1
    LOCAL_EXEC = 2
    NETWORK_SCAN = 3
    PRODUCTION = 4


class ConsentError(ValueError):
    """Raised when consent is not granted."""
    pass


class EnhancedConsentGate:
    """Enhanced consent enforcement with compliance tracking."""
    
    def __init__(self, cli_consent: bool = False, mode: str = "dryrun", 
                 audit_path: str = "logs/consent/audit.jsonl"):
        self.cli_consent = cli_consent
        self.mode = mode
        self.consent_timestamp: Optional[datetime] = None
        self.audit_path = audit_path
        self.consent_history: List[Dict] = []
        Path(audit_path).parent.mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def check_env_consent() -> bool:
        """Check LUMEN_CONSENT environment variable."""
        return os.getenv("LUMEN_CONSENT", "false").lower() in ["true", "1", "yes"]
    
    def verify_consent(self, operation: str = "data_processing"):
        """Verify consent for operation."""
        env_consent = self.check_env_consent()
        
        if not (self.cli_consent or env_consent):
            raise ConsentError(
                f"\n[ERROR] CONSENT REQUIRED for: {operation}\n"
                f"Use: --consent flag OR export LUMEN_CONSENT=true\n"
            )
        
        self.consent_timestamp = datetime.now(timezone.utc)
        logger.info(f"[OK] Consent verified: {operation}")
        
        # Log consent event
        event = {
            "timestamp": self.consent_timestamp.isoformat(),
            "operation": operation,
            "mode": self.mode
        }
        self.consent_history.append(event)
        
        with open(self.audit_path, 'a') as f:
            f.write(json.dumps(event) + '\n')
