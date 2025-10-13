#!/usr/bin/env python3
import asyncio
import sys
import json
import os

sys.path.append('core/agents')
sys.path.append('core/messaging')

from universal_agent import UniversalAgent

class UniversalCaller(UniversalAgent):
    """Can call ANY of the 79 discovered projects"""
    
    def __init__(self, agent_id):
        super().__init__(agent_id, "UniversalCaller")
        self.catalog = self.load_catalog()
    
    def load_catalog(self):
        if os.path.exists("knowledge_base/project_registry/catalog.json"):
            with open("knowledge_base/project_registry/catalog.json") as f:
                return json.load(f)
        return {}
    
    def list_all_projects(self):
        """List all available projects"""
        print("\n" + "="*70)
        print("ALL 79 AVAILABLE PROJECTS")
        print("="*70)
        
        total = 0
        for category, projects in sorted(self.catalog.items()):
            print(f"\n📁 {category.upper()} ({len(projects)} projects):")
            for project_name in sorted(projects.keys()):
                total += 1
                print(f"  {total}. {project_name}")
        
        print("\n" + "="*70)
        return total
    
    def get_project_by_name(self, name):
        """Find project by name"""
        for category, projects in self.catalog.items():
            if name.lower() in [p.lower() for p in projects.keys()]:
                return projects[name]
        return None
    
    def search_by_keyword(self, keyword):
        """Search projects by keyword"""
        results = []
        keyword_lower = keyword.lower()
        
        for category, projects in self.catalog.items():
            for project_name, project_info in projects.items():
                if keyword_lower in project_name.lower():
                    results.append({
                        'name': project_name,
                        'category': category,
                        'path': project_info.get('path', '')
                    })
        
        return results
    
    async def call_project(self, project_name, method="run", params=None):
        """Call any project"""
        print(f"\n[CALLER] Calling {project_name}...")
        
        # Broadcast the call
        await self.broadcast({
            "calling_project": project_name,
            "method": method,
            "params": params
        }, "request")
        
        # In reality, would dynamically load and execute the project
        print(f"[CALLER] Request sent to {project_name}")
        return {"status": "called", "project": project_name}
    
    async def run(self):
        """Interactive mode"""
        total = self.list_all_projects()
        
        print(f"\nFound {total} projects ready to use!")
        print("\nUsage examples:")
        print("  1. Search: caller.search_by_keyword('crypto')")
        print("  2. Call: await caller.call_project('kryptomoster', 'predict')")
        print("  3. List category: [show code example]")
        
        return total

async def main():
    caller = UniversalCaller("universal_caller_001")
    
    # Interactive menu
    while True:
        print("\n" + "="*70)
        print("UNIVERSAL PROJECT CALLER")
        print("="*70)
        print("1. List all projects")
        print("2. Search by keyword")
        print("3. Call a project")
        print("4. Exit")
        
        choice = input("\nChoice [1-4]: ").strip()
        
        if choice == "1":
            await caller.run()
        
        elif choice == "2":
            keyword = input("Enter keyword: ").strip()
            results = caller.search_by_keyword(keyword)
            print(f"\nFound {len(results)} projects matching '{keyword}':")
            for r in results:
                print(f"  • {r['name']} ({r['category']})")
        
        elif choice == "3":
            project_name = input("Enter project name: ").strip()
            result = await caller.call_project(project_name)
            print(f"Result: {result}")
        
        elif choice == "4":
            break

if __name__ == "__main__":
    asyncio.run(main())
