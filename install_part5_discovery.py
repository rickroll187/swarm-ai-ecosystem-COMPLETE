#!/usr/bin/env python3

print("Installing Part 5: Discovery System...")

scanner_code = '''import os
import json
from pathlib import Path

class ProjectScanner:
    def __init__(self, root_dir: str = "projects"):
        self.root_dir = root_dir
        self.catalog = {}
    
    def scan_all_projects(self):
        print(f"[SCANNER] Scanning {self.root_dir}...")
        if not os.path.exists(self.root_dir):
            print(f"[SCANNER] Directory not found")
            return {}
        
        for category in os.listdir(self.root_dir):
            category_path = os.path.join(self.root_dir, category)
            if not os.path.isdir(category_path):
                continue
            self.catalog[category] = {}
            for project in os.listdir(category_path):
                project_path = os.path.join(category_path, project)
                if os.path.isdir(project_path):
                    self.catalog[category][project] = {"path": project_path}
        
        print(f"[SCANNER] Found {self.count_projects()} projects")
        return self.catalog
    
    def count_projects(self):
        return sum(len(projects) for projects in self.catalog.values())
    
    def save_catalog(self, filename: str = "knowledge_base/project_registry/catalog.json"):
        with open(filename, 'w') as f:
            json.dump(self.catalog, f, indent=2)
'''

agent_code = '''import sys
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
'''

with open("core/discovery/project_scanner.py", "w") as f:
    f.write(scanner_code)

with open("meta_agents/discovery/agent.py", "w") as f:
    f.write(agent_code)

print("✓ Part 5 complete!")
print("Next: python install_part6_orchestrator.py")