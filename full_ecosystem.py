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
CrossProjectArbitrageAgent = load_agent("projects/finance_crypto/cross_project_arbitrage/agent.py", "CrossProjectArbitrageAgent")
NotifierAgent = load_agent("projects/notifications/notifier/agent.py", "NotifierAgent")
TelegramNotifierAgent = load_agent("projects/notifications/telegram/agent.py", "TelegramNotifierAgent")

class FullEcosystem:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
        self.generation = 1
    
    def register_all(self):
        print("[ECOSYSTEM] Registering all agent types...")
        self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
        self.factory.register_class("LearnerMeta", LearnerMetaAgent)
        self.factory.register_class("AutoIntegrator", AutoIntegratorAgent)
        self.factory.register_class("CrossProjectArbitrage", CrossProjectArbitrageAgent)
        self.factory.register_class("Notifier", NotifierAgent)
        self.factory.register_class("TelegramNotifier", TelegramNotifierAgent)
        print(f"[ECOSYSTEM] ✓ {len(self.factory.get_available_types())} agent types registered")
    
    async def run_cycle(self):
        print("\n" + "="*70)
        print(f"SELF-EVOLVING ECOSYSTEM - GENERATION {self.generation}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\n")
        
        # Create all agents
        agents = [
            DiscoveryMetaAgent("discovery_001"),
            AutoIntegratorAgent("integrator_001"),
            LearnerMetaAgent("learner_001"),
            CrossProjectArbitrageAgent("arbitrage_001"),
            NotifierAgent("notifier_001"),
            TelegramNotifierAgent("telegram_001")
        ]
        
        print(f"[ECOSYSTEM] Running {len(agents)} agents...\n")
        
        # Run all agents
        tasks = [agent.run() for agent in agents]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        self.generation += 1
        
        # Stats
        print("\n" + "="*70)
        print("CYCLE COMPLETE")
        print("="*70)
        print(f"Generation: {self.generation}")
        print(f"Active Agents: {len(self.bus.get_all_agents())}")
        print(f"Messages: {len(self.bus.messages)}")
        
        # Show integration results
        for i, result in enumerate(results):
            if isinstance(result, int):
                print(f"Agent {i}: Processed {result} items")
        
        print("="*70)
        self.bus.save_logs()
        
        print("\n💡 View dashboard: python dashboard.py")
        print("💡 Call projects: python call_project.py")
    
    async def run_continuous(self, interval_minutes=5):
        print(f"[ECOSYSTEM] Running continuously (every {interval_minutes} min)\n")
        
        while True:
            try:
                await self.run_cycle()
                print(f"\n⏰ Next cycle in {interval_minutes} minutes...\n")
                await asyncio.sleep(interval_minutes * 60)
            except KeyboardInterrupt:
                print("\n👋 Shutting down gracefully...")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                import traceback
                traceback.print_exc()
                await asyncio.sleep(60)

async def main():
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║       SELF-EVOLVING ECOSYSTEM - COMPLETE VERSION            ║
║                                                              ║
║  ✓ Discovers all 79 projects automatically                 ║
║  ✓ Integrates them into unified system                     ║
║  ✓ Live arbitrage monitoring                               ║
║  ✓ Learning from every action                              ║
║  ✓ Telegram alerts to your phone                           ║
║  ✓ Call any project from anywhere                          ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    ecosystem = FullEcosystem()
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
