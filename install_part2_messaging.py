#!/usr/bin/env python3
import os

print("Installing Part 2: Message Bus...")

code = '''import asyncio
from typing import Dict, Any, List, Callable
from datetime import datetime
import json

class MessageBus:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.messages = []
            cls._instance.agents = {}
            cls._instance.agent_registry = {}
        return cls._instance
    
    def register(self, agent_id: str, agent_type: str, callback: Callable):
        self.agents[agent_id] = callback
        self.agent_registry[agent_id] = agent_type
        print(f"[BUS] Registered: {agent_type} ({agent_id[:12]}...)")
    
    async def send(self, sender: str, recipient: str, content: Any, msg_type: str = "info"):
        msg = {
            "id": len(self.messages),
            "sender": sender,
            "sender_type": self.agent_registry.get(sender, "unknown"),
            "recipient": recipient,
            "content": content,
            "type": msg_type,
            "timestamp": datetime.now().isoformat()
        }
        self.messages.append(msg)
        
        if recipient in self.agents:
            await self.agents[recipient](msg)
        elif recipient == "ALL":
            for aid, cb in self.agents.items():
                if aid != sender:
                    await cb(msg)
        elif recipient.startswith("TYPE:"):
            agent_type = recipient.replace("TYPE:", "")
            for aid, atype in self.agent_registry.items():
                if atype == agent_type and aid != sender:
                    await self.agents[aid](msg)
    
    def get_agents_by_type(self, agent_type: str) -> List[str]:
        return [aid for aid, atype in self.agent_registry.items() if atype == agent_type]
    
    def get_all_agents(self) -> Dict[str, str]:
        return self.agent_registry.copy()
    
    def save_logs(self, filename: str = "data/message_log.json"):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.messages, f, indent=2)
'''

with open("core/messaging/message_bus.py", "w") as f:
    f.write(code)

print("✓ Part 2 complete!")
print("Next: python install_part3_factory.py")