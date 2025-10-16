#!/usr/bin/env python3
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
AutoIntegratorAgent = load_agent("meta_agents/integrator/agent.py", "AutoIntegratorAgent")
EnhancedArbitrageAgent = load_agent("projects/finance_crypto/enhanced_arbitrage/agent.py", "EnhancedArbitrageAgent")
NotifierAgent = load_agent("projects/notifications/notifier/agent.py", "NotifierAgent")
TelegramNotifierAgent = load_agent("projects/notifications/telegram/agent.py", "TelegramNotifierAgent")

class EnhancedEcosystem:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
        self.generation = 1
    
    def register_all(self):
        print("[ECOSYSTEM] Registering agents...")
        self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
        self.factory.register_class("LearnerMeta", LearnerMetaAgent)
        self.factory.register_class("AutoIntegrator", AutoIntegratorAgent)
        self.factory.register_class("EnhancedArbitrage", EnhancedArbitrageAgent)
        self.factory.register_class("Notifier", NotifierAgent)
        self.factory.register_class("TelegramNotifier", TelegramNotifierAgent)
        print(f"[ECOSYSTEM] {len(self.factory.get_available_types())} agent types ready")
    
    async def run_cycle(self):
        print("\n" + "="*70)
        print(f"ENHANCED ECOSYSTEM - GENERATION {self.generation}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\n")
        
        agents = [
            DiscoveryMetaAgent("discovery_001"),
            AutoIntegratorAgent("integrator_001"),
            LearnerMetaAgent("learner_001"),
            EnhancedArbitrageAgent("enhanced_arb_001"),
            NotifierAgent("notifier_001"),
            TelegramNotifierAgent("telegram_001")
        ]
        
        print(f"[ECOSYSTEM] Running {len(agents)} agents...\n")
        
        tasks = [agent.run() for agent in agents]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        self.generation += 1
        
        print("\n" + "="*70)
        print("CYCLE COMPLETE")
        print("="*70)
        print(f"Generation: {self.generation}")
        print(f"Active Agents: {len(self.bus.get_all_agents())}")
        print(f"Messages: {len(self.bus.messages)}")
        print("="*70)
        self.bus.save_logs()
    
    async def run_continuous(self, interval_minutes=5):
        print(f"[ECOSYSTEM] Running continuously (every {interval_minutes} min)\n")
        
        while True:
            try:
                await self.run_cycle()
                print(f"\nNext cycle in {interval_minutes} minutes...\n")
                await asyncio.sleep(interval_minutes * 60)
            except KeyboardInterrupt:
                print("\nShutting down...")
                break

async def main():
    print("""
╔══════════════════════════════════════════════════════════════╗
║       ENHANCED ECOSYSTEM - ALL COINS                        ║
║  • 80 projects integrated                                   ║
║  • 24+ coins monitored (ISO + RWA + Major)                 ║
║  • Self-evolving & learning                                 ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    ecosystem = EnhancedEcosystem()
    ecosystem.register_all()
    
    choice = input("\nRun (1) Once or (2) Continuously? [1/2]: ").strip()
    
    if choice == "2":
        interval = input("Cycle interval in minutes [default 5]: ").strip()
        interval = int(interval) if interval else 5
        await ecosystem.run_continuous(interval_minutes=interval)
    else:
        await ecosystem.run_cycle()

if __name__ == "__main__":
    asyncio.run(main())
