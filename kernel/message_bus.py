"""Message Bus - Agent communication."""
import asyncio
from typing import Dict, Any, Callable, List
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    """Message structure."""
    id: str
    from_agent: str
    to_agent: str
    type: str
    payload: Dict[Any, Any]
    timestamp: datetime


class MessageBus:
    """Local message bus."""
    
    def __init__(self):
        self.queues: Dict[str, asyncio.Queue] = {}
        self.subscribers: Dict[str, List[Callable]] = {}
    
    def create_queue(self, agent_id: str) -> asyncio.Queue:
        """Create queue for agent."""
        if agent_id not in self.queues:
            self.queues[agent_id] = asyncio.Queue()
        return self.queues[agent_id]
    
    async def send(self, message: Message):
        """Send message."""
        if message.to_agent not in self.queues:
            self.create_queue(message.to_agent)
        
        await self.queues[message.to_agent].put(message)
    
    async def receive(self, agent_id: str, timeout: float = None) -> Message:
        """Receive message."""
        if agent_id not in self.queues:
            self.create_queue(agent_id)
        
        try:
            if timeout:
                return await asyncio.wait_for(
                    self.queues[agent_id].get(),
                    timeout=timeout
                )
            else:
                return await self.queues[agent_id].get()
        except asyncio.TimeoutError:
            return None
