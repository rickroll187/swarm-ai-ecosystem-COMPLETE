import asyncio
from typing import Dict, Any, List
from datetime import datetime

class MessageBus:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.messages = []
            cls._instance.agents = {}
        return cls._instance
    
    def register(self, agent_id, callback):
        self.agents[agent_id] = callback
    
    async def send(self, sender, recipient, content, msg_type="info"):
        msg = {"sender": sender, "recipient": recipient, "content": content, 
               "type": msg_type, "time": datetime.now().isoformat()}
        self.messages.append(msg)
        if recipient in self.agents:
            await self.agents[recipient](msg)
        elif recipient == "ALL":
            for aid, cb in self.agents.items():
                if aid != sender:
                    await cb(msg)

class Agent:
    def __init__(self, agent_id):
        self.id = agent_id
        self.bus = MessageBus()
        self.inbox = []
        self.bus.register(agent_id, self.receive)
    
    async def receive(self, msg):
        self.inbox.append(msg)
        print(f"[{self.id}] Got message from {msg['sender']}: {msg['type']}")
    
    async def send(self, to, content, msg_type="info"):
        await self.bus.send(self.id, to, content, msg_type)
    
    async def broadcast(self, content, msg_type="info"):
        await self.send("ALL", content, msg_type)
