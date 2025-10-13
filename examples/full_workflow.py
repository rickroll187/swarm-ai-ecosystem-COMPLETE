#!/usr/bin/env python3
"""Complete end-to-end workflow."""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from core.swarm_director import SwarmDirector
from agents.researcher import ResearchAgent
from integrations.borg_god_trader import BorgGodTraderAdapter


async def main():
    print("🚀 Complete Workflow Example")
    print("="*70 + "\n")
    
    # 1. Run Swarm Audit
    print("1️⃣  Running Swarm Audit...")
    director = SwarmDirector(consent=True, mode="dryrun")
    audit_results = await director.run_full_audit("Security assessment")
    print(f"   ✅ Audit ID: {audit_results['audit_id']}")
    print(f"   Duration: {audit_results['elapsed_seconds']:.2f}s\n")
    
    # 2. Research Task
    print("2️⃣  Running Research Agent...")
    researcher = ResearchAgent("researcher_001")
    research = await researcher.research("crypto market trends")
    print(f"   ✅ {research['summary']}")
    print(f"   Insights: {len(research['key_insights'])}\n")
    
    # 3. Crypto Analysis
    print("3️⃣  Analyzing Crypto Opportunity...")
    trader = BorgGodTraderAdapter(testnet=True)
    await trader.connect()
    opportunity = await trader.analyze_opportunity("BTC/USD")
    print(f"   ✅ Signal: {opportunity['signal']}")
    print(f"   Entry: ${opportunity['entry_price']:,.2f}\n")
    
    print("="*70)
    print("✅ Complete Workflow Finished!\n")


if __name__ == "__main__":
    asyncio.run(main())
