#!/usr/bin/env python3
"""Hello SwarmAI - Your First Script"""
import asyncio
from core.swarm_director import EnhancedSwarmDirector

async def main():
    print("👋 Hello from SwarmAI Ecosystem!")
    print("="*60)
    
    director = EnhancedSwarmDirector(consent=True, mode="dryrun")
    print("\n🚀 Running test audit...")
    
    results = await director.run_audit("Hello World Test")
    
    print(f"\n✅ Complete!")
    print(f"   Audit ID: {results['audit_id']}")
    print(f"   Duration: {results['elapsed_seconds']}s")
    print("\n💪 Your SwarmAI ecosystem is working!\n")

if __name__ == "__main__":
    asyncio.run(main())
