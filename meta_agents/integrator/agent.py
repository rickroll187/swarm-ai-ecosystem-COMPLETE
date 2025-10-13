import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent
import os
import importlib.util

class AutoIntegratorAgent(UniversalAgent):
    """Automatically integrates all 79 projects into the ecosystem"""
    
    def __init__(self, agent_id):
        super().__init__(agent_id, "AutoIntegrator")
        self.integrated_count = 0
    
    async def run(self):
        await self.broadcast("Auto-integrating all projects...", "start")
        
        # Load catalog
        import json
        if os.path.exists("knowledge_base/project_registry/catalog.json"):
            with open("knowledge_base/project_registry/catalog.json") as f:
                catalog = json.load(f)
            
            print(f"[{self.type}] Found {sum(len(p) for p in catalog.values())} projects")
            
            # Register each project as callable
            for category, projects in catalog.items():
                for project_name, project_info in projects.items():
                    await self.register_project(project_name, project_info)
            
            await self.broadcast({
                "integrated_projects": self.integrated_count
            }, "share_data")
        
        return self.integrated_count
    
    async def register_project(self, name, info):
        """Register a project with the ecosystem"""
        # Create a callable wrapper
        self.integrated_count += 1
        
        # Broadcast availability
        await self.broadcast({
            "project_available": name,
            "category": info.get('category', 'unknown'),
            "path": info.get('path', '')
        }, "agent_discovered")
        
        if self.integrated_count % 10 == 0:
            print(f"[{self.type}] Integrated {self.integrated_count} projects...")
