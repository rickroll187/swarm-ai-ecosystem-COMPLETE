#!/usr/bin/env python3

print("Installing Part 4: Universal Agent...")

code = '''import asyncio
import os
from typing import Dict, Any, Optional
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

import sys
sys.path.append('core/messaging')
sys.path.append('core/factory')

from message_bus import MessageBus
from agent_factory import AgentFactory

class UniversalAgent:
    def __init__(self, agent_id: str, agent_type: str, **kwargs):
        self.id = agent_id
        self.type = agent_type
        self.bus = MessageBus()
        self.factory = AgentFactory()
        self.inbox = []
        self.spawned_children = []
        self.performance_metrics = {"attempts": 0, "successes": 0}
        self.bus.register(agent_id, agent_type, self.receive)
    
    async def receive(self, msg: Dict):
        self.inbox.append(msg)
        if msg['type'] == "share_data":
            await self.on_data_received(msg)
        elif msg['type'] == "alert":
            await self.on_alert_received(msg)
    
    async def send(self, recipient: str, content: Any, msg_type: str = "info"):
        await self.bus.send(self.id, recipient, content, msg_type)
    
    async def broadcast(self, content: Any, msg_type: str = "info"):
        await self.send("ALL", content, msg_type)
    
    async def send_to_type(self, agent_type: str, content: Any, msg_type: str = "info"):
        await self.send(f"TYPE:{agent_type}", content, msg_type)
    
    async def spawn_agent(self, agent_type: str, reason: str = "", config: Dict = None):
        agent = await self.factory.spawn(agent_type, self.id, config)
        if agent:
            self.spawned_children.append(agent.id)
        return agent
    
    async def ensure_agent_exists(self, agent_type: str, reason: str = ""):
        existing = self.bus.get_agents_by_type(agent_type)
        if not existing:
            agent = await self.spawn_agent(agent_type, reason)
            return agent.id if agent else None
        return existing[0]
    
    def record_attempt(self, success: bool):
        self.performance_metrics["attempts"] += 1
        if success:
            self.performance_metrics["successes"] += 1
    
    def get_env(self, key: str, default: str = None) -> str:
        return os.getenv(key, default)
    
    async def run(self):
        raise NotImplementedError
    
    async def on_data_received(self, msg: Dict):
        pass
    
    async def on_alert_received(self, msg: Dict):
        pass
'''

with open("core/agents/universal_agent.py", "w") as f:
    f.write(code)

print("✓ Part 4 complete!")
print("Next: python install_part5_discovery.py")