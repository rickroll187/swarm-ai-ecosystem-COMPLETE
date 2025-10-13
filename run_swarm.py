import asyncio
import sys
import importlib.util

# Load Bug Bounty Agent
spec1 = importlib.util.spec_from_file_location(
    "bug_agent", 
    "projects/safety_security/bug_bounty_hunter/agent.py"
)
bug_module = importlib.util.module_from_spec(spec1)
spec1.loader.exec_module(bug_module)
BugBountyAgent = bug_module.BugBountyAgent

# Load Arbitrage Agent
spec2 = importlib.util.spec_from_file_location(
    "arb_agent",
    "projects/finance_crypto/arbitrage_scanner/agent.py"
)
arb_module = importlib.util.module_from_spec(spec2)
sys.path.insert(0, 'core/agents')
spec2.loader.exec_module(arb_module)
ArbitrageAgent = arb_module.ArbitrageAgent

async def main():
    print("="*60)
    print("AGENT SWARM - COMMUNICATING AGENTS")
    print("="*60)
    
    # Create agents
    bug_agent = BugBountyAgent("example.com")
    arb_agent = ArbitrageAgent()
    
    # Run concurrently
    results = await asyncio.gather(
        bug_agent.run(),
        arb_agent.run()
    )
    
    print("\n" + "="*60)
    print("RESULTS:")
    print(f"  Bug Findings: {len(results[0])}")
    print(f"  Arbitrage Opps: {len(results[1])}")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(main())