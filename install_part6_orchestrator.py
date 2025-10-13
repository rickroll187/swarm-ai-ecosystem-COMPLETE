#!/usr/bin/env python3

print("Installing Part 6: Orchestrator...")

code = '''#!/usr/bin/env python3
import asyncio
import sys
import importlib.util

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

DiscoveryMetaAgent = load_agent("meta_agents/discovery/agent.py", "DiscoveryMetaAgent")

class Orchestrator:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
    
    def register_templates(self):
        self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
    
    async def run(self):
        print("="*60)
        print("SELF-EVOLVING ECOSYSTEM")
        print("="*60)
        discovery = DiscoveryMetaAgent("discovery_001")
        await discovery.run()
        print("="*60)
        print(f"Messages: {len(self.bus.messages)}")
        self.bus.save_logs()

async def main():
    orch = Orchestrator()
    orch.register_templates()
    await orch.run()

if __name__ == "__main__":
    asyncio.run(main())
'''

with open("self_evolving_orchestrator.py", "w") as f:
    f.write(code)

print("✓ Part 6 complete!")
print("\n" + "="*60)
print("✅ INSTALLATION COMPLETE!")
print("="*60)
print("\n🚀 RUN IT:")
print("  python self_evolving_orchestrator.py")
print("="*60)