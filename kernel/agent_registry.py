"""Agent Registry - Track agents."""
from typing import Dict, List, Optional
from datetime import datetime, timezone
from dataclasses import dataclass, field


@dataclass
class AgentInfo:
    """Agent information."""
    agent_id: str
    agent_type: str
    status: str
    registered_at: datetime
    last_heartbeat: datetime
    tasks_completed: int = 0


class AgentRegistry:
    """Central agent registry."""
    
    def __init__(self):
        self.agents: Dict[str, AgentInfo] = {}
        self.type_index: Dict[str, List[str]] = {}
    
    def register_agent(self, agent_id: str, agent_type: str) -> AgentInfo:
        """Register agent."""
        now = datetime.now(timezone.utc)
        
        agent_info = AgentInfo(
            agent_id=agent_id,
            agent_type=agent_type,
            status="idle",
            registered_at=now,
            last_heartbeat=now
        )
        
        self.agents[agent_id] = agent_info
        
        if agent_type not in self.type_index:
            self.type_index[agent_type] = []
        self.type_index[agent_type].append(agent_id)
        
        return agent_info
    
    def get_agents_by_type(self, agent_type: str) -> List[AgentInfo]:
        """Get agents of type."""
        agent_ids = self.type_index.get(agent_type, [])
        return [self.agents[aid] for aid in agent_ids if aid in self.agents]
    
    def get_stats(self) -> Dict:
        """Get statistics."""
        return {
            "total_agents": len(self.agents),
            "by_type": {k: len(v) for k, v in self.type_index.items()}
        }
