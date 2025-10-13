#!/usr/bin/env python3

print("Installing Part 3: Agent Factory...")

code = '''import asyncio
from typing import Dict, Type, Any, Optional
import importlib.util
import sys

class AgentFactory:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.templates = {}
            cls._instance.spawned = {}
            cls._instance.counters = {}
        return cls._instance
    
    def register_class(self, agent_type: str, agent_class: Type, default_config: Dict = None):
        self.templates[agent_type] = {
            'class': agent_class,
            'config': default_config or {}
        }
        self.counters[agent_type] = 0
        print(f"[FACTORY] Class registered: {agent_type}")
    
    async def spawn(self, agent_type: str, requester_id: str, config: Dict = None, auto_start: bool = True):
        if agent_type not in self.templates:
            return None
        
        template = self.templates[agent_type]
        self.counters[agent_type] += 1
        agent_id = f"{agent_type}_{self.counters[agent_type]:04d}"
        agent_config = {**template['config'], **(config or {})}
        
        try:
            agent_class = template['class']
            agent = agent_class(agent_id, **agent_config)
            self.spawned[agent_id] = agent
            print(f"[FACTORY] SPAWNED: {agent_type}")
            if auto_start:
                asyncio.create_task(agent.run())
            return agent
        except Exception as e:
            print(f"[FACTORY] Spawn failed: {e}")
            return None
    
    def get_available_types(self):
        return list(self.templates.keys())
    
    def get_spawned_agents(self):
        return self.spawned.copy()
'''

with open("core/factory/agent_factory.py", "w") as f:
    f.write(code)

print("✓ Part 3 complete!")
print("Next: python install_part4_agents.py")