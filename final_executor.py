#!/usr/bin/env python3
import asyncio
import sys
import json
import os
import importlib.util
from pathlib import Path

sys.path.append('core/agents')
sys.path.append('core/messaging')

from universal_agent import UniversalAgent

class FinalExecutor(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "FinalExecutor")
        self.catalog = self.load_catalog()
        self.execution_history = []
        
        self.project_configs = {
            "kryptomoster": {"args": ["--consent"]},
            "swarm_sentinel": {"args": ["--consent"]},
            "digital_shield": {"args": ["--mode", "auto"]},
            "bug_bounty_hunter": {"args": []},
        }
    
    def load_catalog(self):
        if os.path.exists("knowledge_base/project_registry/catalog.json"):
            with open("knowledge_base/project_registry/catalog.json") as f:
                return json.load(f)
        return {}
    
    def list_all_projects(self):
        print("\n" + "="*70)
        print("ALL 80 PROJECTS - FINAL EXECUTOR")
        print("="*70)
        
        total = 0
        for category, projects in sorted(self.catalog.items()):
            print(f"\n{category.upper()} ({len(projects)} projects):")
            for project_name in sorted(projects.keys()):
                total += 1
                status = "✅" if project_name in self.project_configs else "  "
                print(f"  {status} {total}. {project_name}")
        
        print("="*70)
        return total
    
    def search_by_keyword(self, keyword):
        results = []
        for category, projects in self.catalog.items():
            for project_name in projects:
                if keyword.lower() in project_name.lower():
                    results.append({"name": project_name, "category": category})
        return results
    
    async def execute_project(self, project_name):
        print(f"\n[EXECUTOR] Executing {project_name}...")
        
        project_info = None
        for category, projects in self.catalog.items():
            if project_name in projects:
                project_info = projects[project_name]
                break
        
        if not project_info:
            return {"status": "error"}
        
        project_path = project_info.get('path', '')
        result = await self.try_agent_class(project_path)
        
        if not result or result.get("status") != "success":
            result = await self.try_import(project_path)
        
        self.execution_history.append({"project": project_name, "status": result.get("status")})
        print(f"[EXECUTOR] Status: {result.get('status')}")
        
        return result
    
    async def try_agent_class(self, project_path):
        agent_files = list(Path(project_path).rglob("*agent*.py"))
        if not agent_files:
            return None
        
        try:
            spec = importlib.util.spec_from_file_location("dynamic", str(agent_files[0]))
            module = importlib.util.module_from_spec(spec)
            sys.path.insert(0, os.path.dirname(str(agent_files[0])))
            spec.loader.exec_module(module)
            
            for name in dir(module):
                obj = getattr(module, name)
                if isinstance(obj, type) and name.endswith('Agent'):
                    agent = obj(f"dynamic_{name}")
                    if hasattr(agent, 'run'):
                        result = await agent.run()
                        return {"status": "success", "result": result}
            return None
        except:
            return None
    
    async def try_import(self, project_path):
        main_file = os.path.join(project_path, "main.py")
        if not os.path.exists(main_file):
            return {"status": "error"}
        
        try:
            original_argv = sys.argv.copy()
            sys.argv = ["main.py"]
            
            spec = importlib.util.spec_from_file_location("main", main_file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            sys.argv = original_argv
            return {"status": "success"}
        except:
            return {"status": "error"}
    
    async def run(self):
        total = self.list_all_projects()
        print(f"\n{total} projects ready")
        return total

async def main():
    executor = FinalExecutor("final_executor_001")
    
    while True:
        print("\n" + "="*70)
        print("FINAL EXECUTOR")
        print("="*70)
        print("1. List all projects")
        print("2. Search")
        print("3. Execute single")
        print("4. Batch execute")
        print("5. History")
        print("6. Exit")
        
        choice = input("\nChoice [1-6]: ").strip()
        
        if choice == "1":
            await executor.run()
        elif choice == "2":
            keyword = input("Search: ").strip()
            results = executor.search_by_keyword(keyword)
            print(f"\nFound {len(results)} results:")
            for r in results:
                print(f"  {r['name']} ({r['category']})")
        elif choice == "3":
            project = input("Project: ").strip()
            await executor.execute_project(project)
        elif choice == "4":
            projects = input("Projects (comma-separated): ").strip().split(",")
            for p in [x.strip() for x in projects]:
                await executor.execute_project(p)
        elif choice == "5":
            print(f"\nHistory ({len(executor.execution_history)}):")
            for e in executor.execution_history[-10:]:
                print(f"  {e['project']}: {e['status']}")
        elif choice == "6":
            break

if __name__ == "__main__":
    asyncio.run(main())
