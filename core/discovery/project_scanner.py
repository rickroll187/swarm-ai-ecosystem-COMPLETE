import os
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
