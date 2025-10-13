#!/usr/bin/env python3
"""
AI medical diagnosis
Category: Healthcare
"""
import asyncio
import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from core.swarm_director import SwarmDirector


async def main():
    parser = argparse.ArgumentParser(description="AI medical diagnosis")
    parser.add_argument("--consent", action="store_true", required=True)
    parser.add_argument("--mode", choices=["dryrun", "local"], default="dryrun")
    parser.add_argument("--task", default="Execute medical_diagnosis")
    
    args = parser.parse_args()
    
    print(f"\n🚀 AI medical diagnosis")
    print("="*70)
    
    director = SwarmDirector(consent=args.consent, mode=args.mode)
    results = await director.run_full_audit(args.task)
    
    print(f"\n✅ medical_diagnosis Complete!")
    print(f"Audit ID: {results['audit_id']}")
    print(f"Duration: {results['elapsed_seconds']:.2f}s\n")


if __name__ == "__main__":
    asyncio.run(main())
