"""
Consent Aware Tutors - SwarmAI Use Case
Category: Education
"""

import asyncio
import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from core.swarm_director import SwarmDirector
from core.consent_gate import ConsentError


class ConsentAwareTutors:
    """Implementation for consent_aware_tutors."""
    
    def __init__(self, consent: bool = False, mode: str = "dryrun"):
        self.director = SwarmDirector(consent=consent, mode=mode)
    
    async def run(self, task: str):
        """Execute use case."""
        print(f"[START] Running consent_aware_tutors...")
        results = await self.director.run_full_audit(task)
        print(f"[OK] Completed: {results['audit_id']}")
        return results


async def main():
    parser = argparse.ArgumentParser(description="Consent_Aware_Tutors")
    parser.add_argument("--consent", action="store_true", required=True)
    parser.add_argument("--mode", choices=["dryrun", "local", "production"], default="dryrun")
    parser.add_argument("--task", default="Execute consent_aware_tutors")
    
    args = parser.parse_args()
    
    use_case = ConsentAwareTutors(consent=args.consent, mode=args.mode)
    await use_case.run(args.task)


if __name__ == "__main__":
    asyncio.run(main())
