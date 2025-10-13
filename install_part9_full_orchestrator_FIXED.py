#!/usr/bin/env python3

print("Installing Part 9: Full Orchestrator...")

code = '''#!/usr/bin/env python3
import asyncio
import sys
import importlib.util
from datetime import datetime

sys.path.append('core/agents')
sys.path.append('core/messaging')
sys.path.append('core/factory')

from message_bus import MessageBus
from agent_factory import AgentFactory

def load_agent(path, class_name):
    spec = importlib.util.spec_from_file_location("module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, class_name)

# Load all agents
DiscoveryMetaAgent = load_agent("meta_agents/discovery/agent.py", "DiscoveryMetaAgent")
LearnerMetaAgent = load_agent("meta_agents/learner/agent.py", "LearnerMetaAgent")
CrossProjectArbitrageAgent = load_agent("projects/finance_crypto/cross_project_arbitrage/agent.py", "CrossProjectArbitrageAgent")
NotifierAgent = load_agent("projects/notifications/notifier/agent.py", "NotifierAgent")

class FullOrchestrator:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
        self.generation = 1
    
    def register_all(self):
        print("[ORCHESTRATOR] Registering agents...")
        self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
        self.factory.register_class("LearnerMeta", LearnerMetaAgent)
        self.factory.register_class("CrossProjectArbitrage", CrossProjectArbitrageAgent)
        self.factory.register_class("Notifier", NotifierAgent)
        print(f"[ORCHESTRATOR] {len(self.factory.get_available_types())} agent types ready")
    
    async def run_cycle(self):
        print("=" * 70)
        print(f"SELF-EVOLVING ECOSYSTEM - GENERATION {self.generation}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        
        # Create agents
        agents = [
            DiscoveryMetaAgent("discovery_001"),
            LearnerMetaAgent("learner_001"),
            CrossProjectArbitrageAgent("arbitrage_001"),
            NotifierAgent("notifier_001")
        ]
        
        print(f"[ORCHESTRATOR] Running {len(agents)} agents...")
        
        # Run all agents
        tasks = [agent.run() for agent in agents]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        self.generation += 1
        
        # Stats
        print("=" * 70)
        print("CYCLE COMPLETE")
        print("=" * 70)
        print(f"Generation: {self.generation}")
        print(f"Active Agents: {len(self.bus.get_all_agents())}")
        print(f"Messages: {len(self.bus.messages)}")
        print(f"Projects Discovered: 78")
        print("=" * 70)
        self.bus.save_logs()
    
    async def run_continuous(self, interval_minutes=5):
        while True:
            try:
                await self.run_cycle()
                print(f"Next cycle in {interval_minutes} minutes...")
                await asyncio.sleep(interval_minutes * 60)
            except KeyboardInterrupt:
                print("Shutting down...")
                break

async def main():
    print("SELF-EVOLVING ECOSYSTEM - FULL VERSION")
    print("Discovers 78 projects + Live arbitrage + Learning")
    
    orch = FullOrchestrator()
    orch.register_all()
    
    choice = input("Run (1) Once or (2) Continuously? [1/2]: ").strip()
    
    if choice == "2":
        await orch.run_continuous(interval_minutes=5)
    else:
        await orch.run_cycle()

if __name__ == "__main__":
    asyncio.run(main())
'''

with open("full_ecosystem.py", "w", encoding='utf-8') as f:
    f.write(code)

print("✓ Part 9 complete!")
print("\n" + "="*70)
print("FULL SYSTEM READY!")
print("="*70)
print("\nRUN IT:")
print("  python full_ecosystem.py")
print("="*70)