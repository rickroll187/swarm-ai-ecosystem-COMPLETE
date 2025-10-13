import sys
sys.path.append('core/agents')
sys.path.append('core/discovery')
from universal_agent import UniversalAgent
from project_scanner import ProjectScanner

class DiscoveryMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "DiscoveryMeta")
        self.scanner = ProjectScanner()
    
    async def run(self):
        await self.broadcast("Discovering projects...", "start")
        self.catalog = self.scanner.scan_all_projects()
        self.scanner.save_catalog()
        await self.broadcast({"total_projects": self.scanner.count_projects()}, "share_data")
        return self.catalog
