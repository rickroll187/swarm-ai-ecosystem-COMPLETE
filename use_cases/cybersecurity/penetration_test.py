#!/usr/bin/env python3
"""
Ethical penetration testing
Category: Cybersecurity
"""
import asyncio
import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from core.swarm_director import SwarmDirector


async def main():
    parser = argparse.ArgumentParser(description="Ethical penetration testing")
    parser.add_argument("--consent", action="store_true", required=True)
    parser.add_argument("--mode", choices=["dryrun", "local"], default="dryrun")
    parser.add_argument("--task", default="Execute penetration_test")
    
    args = parser.parse_args()
    
    print(f"\n🚀 Ethical penetration testing")
    print("="*70)
    
    director = SwarmDirector(consent=args.consent, mode=args.mode)
    results = await director.run_full_audit(args.task)
    
    print(f"\n✅ penetration_test Complete!")
    print(f"Audit ID: {results['audit_id']}")
    print(f"Duration: {results['elapsed_seconds']:.2f}s\n")


if __name__ == "__main__":
    asyncio.run(main())
