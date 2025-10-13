"""Agent Role Definitions."""
from typing import List, Dict, Any
from dataclasses import dataclass, field
from enum import Enum


class AgentType(Enum):
    RESEARCHER = "researcher"
    COMPILER = "compiler"
    CODER = "coder"
    REDTEAM = "redteam"
    MONITOR = "monitor"


@dataclass
class AgentConfig:
    agent_id: str
    agent_type: AgentType
    name: str
    description: str
    max_loops: int = 1
    temperature: float = 0.3
    tools: List[str] = field(default_factory=list)
    system_prompt: str = ""


class SwarmRoster:
    """Manages the 20-agent swarm composition."""
    
    def __init__(self):
        self.agents: List[AgentConfig] = []
        self._build_roster()
    
    def _build_roster(self):
        # 8 Researchers
        specializations = ["OWASP", "DeFi", "Crypto", "Network", "API", "Dependencies", "Config", "SmartContract"]
        for idx, spec in enumerate(specializations, 1):
            self.agents.append(AgentConfig(
                agent_id=f"researcher_{idx:02d}",
                agent_type=AgentType.RESEARCHER,
                name=f"Researcher-{spec}",
                description=f"Security researcher specialized in {spec}",
                max_loops=3,
                temperature=0.2,
                tools=[f"{spec.lower()}_scanner"]
            ))
        
        # 4 Compilers
        for idx in range(1, 5):
            self.agents.append(AgentConfig(
                agent_id=f"compiler_{idx:02d}",
                agent_type=AgentType.COMPILER,
                name=f"Compiler-{idx}",
                description="Report compilation specialist",
                max_loops=2,
                temperature=0.1
            ))
        
        # 4 Coders
        for idx in range(1, 5):
            self.agents.append(AgentConfig(
                agent_id=f"coder_{idx:02d}",
                agent_type=AgentType.CODER,
                name=f"Coder-{idx}",
                description="Security patch developer",
                max_loops=2,
                temperature=0.3
            ))
        
        # 2 Red Team
        for idx in range(1, 3):
            self.agents.append(AgentConfig(
                agent_id=f"redteam_{idx:02d}",
                agent_type=AgentType.REDTEAM,
                name=f"RedTeam-{idx}",
                description="Sandboxed exploit validator",
                max_loops=1,
                temperature=0.5
            ))
        
        # 2 Monitors
        self.agents.append(AgentConfig(
            agent_id="monitor_wazuh",
            agent_type=AgentType.MONITOR,
            name="Wazuh-Monitor",
            description="SIEM monitoring"
        ))
        
        self.agents.append(AgentConfig(
            agent_id="monitor_suricata",
            agent_type=AgentType.MONITOR,
            name="Suricata-Analyzer",
            description="Network IDS analysis"
        ))
    
    def get_agents_by_type(self, agent_type: AgentType) -> List[AgentConfig]:
        return [a for a in self.agents if a.agent_type == agent_type]
