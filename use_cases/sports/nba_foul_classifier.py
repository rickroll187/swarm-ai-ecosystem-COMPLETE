"""
Nba Foul Classifier - SwarmAI Use Case
Category: Sports
"""

import asyncio
import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from core.swarm_director import SwarmDirector
from core.consent_gate import ConsentError


class NbaFoulClassifier:
    """Implementation for nba_foul_classifier."""
    
    def __init__(self, consent: bool = False, mode: str = "dryrun"):
        self.director = SwarmDirector(consent=consent, mode=mode)
    
    async def run(self, task: str):
        """Execute use case."""
        print(f"[START] Running nba_foul_classifier...")
        results = await self.director.run_full_audit(task)
        print(f"[OK] Completed: {results['audit_id']}")
        return results


async def main():
    parser = argparse.ArgumentParser(description="Nba_Foul_Classifier")
    parser.add_argument("--consent", action="store_true", required=True)
    parser.add_argument("--mode", choices=["dryrun", "local", "production"], default="dryrun")
    parser.add_argument("--task", default="Execute nba_foul_classifier")
    
    args = parser.parse_args()
    
    use_case = NbaFoulClassifier(consent=args.consent, mode=args.mode)
    await use_case.run(args.task)


if __name__ == "__main__":
    asyncio.run(main())
