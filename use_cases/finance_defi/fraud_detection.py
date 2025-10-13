"""
Fraud Detection - SwarmAI Use Case
Category: Finance_Defi
"""

import asyncio
import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from core.swarm_director import SwarmDirector
from core.consent_gate import ConsentError


class FraudDetection:
    """Implementation for fraud_detection."""
    
    def __init__(self, consent: bool = False, mode: str = "dryrun"):
        self.director = SwarmDirector(consent=consent, mode=mode)
    
    async def run(self, task: str):
        """Execute use case."""
        print(f"[START] Running fraud_detection...")
        results = await self.director.run_full_audit(task)
        print(f"[OK] Completed: {results['audit_id']}")
        return results


async def main():
    parser = argparse.ArgumentParser(description="Fraud_Detection")
    parser.add_argument("--consent", action="store_true", required=True)
    parser.add_argument("--mode", choices=["dryrun", "local", "production"], default="dryrun")
    parser.add_argument("--task", default="Execute fraud_detection")
    
    args = parser.parse_args()
    
    use_case = FraudDetection(consent=args.consent, mode=args.mode)
    await use_case.run(args.task)


if __name__ == "__main__":
    asyncio.run(main())
