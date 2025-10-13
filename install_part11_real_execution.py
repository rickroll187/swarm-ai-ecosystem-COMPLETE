#!/usr/bin/env python3

print("Installing Part 11: Real Project Execution...")

# ENHANCED UNIVERSAL CALLER WITH REAL EXECUTION
caller_code = '''#!/usr/bin/env python3
import asyncio
import sys
import json
import os
import importlib.util
from pathlib import Path

sys.path.append('core/agents')
sys.path.append('core/messaging')

from universal_agent import UniversalAgent

class ExecutableProjectCaller(UniversalAgent):
    """Can ACTUALLY EXECUTE any of the 80 projects"""
    
    def __init__(self, agent_id):
        super().__init__(agent_id, "ExecutableCaller")
        self.catalog = self.load_catalog()
    
    def load_catalog(self):
        if os.path.exists("knowledge_base/project_registry/catalog.json"):
            with open("knowledge_base/project_registry/catalog.json") as f:
                return json.load(f)
        return {}
    
    def list_all_projects(self):
        """List all available projects"""
        print("\\n" + "="*70)
        print("ALL 80 EXECUTABLE PROJECTS")
        print("="*70)
        
        total = 0
        for category, projects in sorted(self.catalog.items()):
            print(f"\\n📁 {category.upper()} ({len(projects)} projects):")
            for project_name in sorted(projects.keys()):
                total += 1
                print(f"  {total}. {project_name}")
        
        print("\\n" + "="*70)
        return total
    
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
    
    async def execute_project(self, project_name, method="run", params=None):
        """ACTUALLY EXECUTE a project"""
        print(f"\\n[EXECUTOR] Executing {project_name}...")
        
        # Find project
        project_info = None
        for category, projects in self.catalog.items():
            if project_name in projects:
                project_info = projects[project_name]
                break
        
        if not project_info:
            print(f"[EXECUTOR] ❌ Project '{project_name}' not found")
            return {"status": "error", "message": "Project not found"}
        
        project_path = project_info.get('path', '')
        print(f"[EXECUTOR] Found at: {project_path}")
        
        # Broadcast execution start
        await self.broadcast({
            "executing_project": project_name,
            "method": method,
            "params": params
        }, "start")
        
        # Try to find and execute agent file
        agent_files = []
        for file in Path(project_path).rglob("*.py"):
            if file.name in ["agent.py", "main.py", "app.py"]:
                agent_files.append(str(file))
        
        if agent_files:
            print(f"[EXECUTOR] Found {len(agent_files)} executable file(s)")
            
            # Try to load and execute
            try:
                result = await self.load_and_execute(agent_files[0], method, params)
                
                # Broadcast success
                await self.broadcast({
                    "project_executed": project_name,
                    "result": result
                }, "share_data")
                
                return {"status": "success", "result": result}
            
            except Exception as e:
                print(f"[EXECUTOR] ❌ Execution error: {str(e)[:100]}")
                return {"status": "error", "message": str(e)}
        else:
            print(f"[EXECUTOR] ⚠️  No executable files found")
            return {"status": "error", "message": "No executable files"}
    
    async def load_and_execute(self, file_path, method, params):
        """Load module and execute"""
        print(f"[EXECUTOR] Loading {file_path}...")
        
        # Load module
        spec = importlib.util.spec_from_file_location("dynamic_project", file_path)
        module = importlib.util.module_from_spec(spec)
        
        # Add paths
        sys.path.insert(0, os.path.dirname(file_path))
        sys.path.insert(0, 'core/agents')
        
        try:
            spec.loader.exec_module(module)
            
            # Find agent class (usually named *Agent)
            agent_class = None
            for name in dir(module):
                obj = getattr(module, name)
                if isinstance(obj, type) and name.endswith('Agent'):
                    agent_class = obj
                    break
            
            if agent_class:
                print(f"[EXECUTOR] Found agent class: {agent_class.__name__}")
                
                # Create instance
                agent_id = f"dynamic_{agent_class.__name__}_{id(self)}"
                agent = agent_class(agent_id)
                
                # Execute run method
                if hasattr(agent, 'run'):
                    print(f"[EXECUTOR] ✓ Executing run()...")
                    result = await agent.run()
                    print(f"[EXECUTOR] ✓ Complete! Result: {type(result).__name__}")
                    return result
                else:
                    return {"message": "No run method found"}
            else:
                return {"message": "No agent class found"}
        
        except Exception as e:
            print(f"[EXECUTOR] Error: {str(e)[:200]}")
            import traceback
            traceback.print_exc()
            return {"error": str(e)}
    
    async def run(self):
        """Interactive mode"""
        total = self.list_all_projects()
        print(f"\\nFound {total} projects ready to EXECUTE!")
        return total

async def main():
    caller = ExecutableProjectCaller("executable_caller_001")
    
    # Interactive menu
    while True:
        print("\\n" + "="*70)
        print("EXECUTABLE PROJECT CALLER")
        print("="*70)
        print("1. List all projects")
        print("2. Search by keyword")
        print("3. EXECUTE a project")
        print("4. Batch execute (multiple projects)")
        print("5. Exit")
        
        choice = input("\\nChoice [1-5]: ").strip()
        
        if choice == "1":
            await caller.run()
        
        elif choice == "2":
            keyword = input("Enter keyword: ").strip()
            results = caller.search_by_keyword(keyword)
            print(f"\\nFound {len(results)} projects matching '{keyword}':")
            for r in results:
                print(f"  • {r['name']} ({r['category']})")
        
        elif choice == "3":
            project_name = input("Enter project name (e.g. kryptomoster): ").strip()
            result = await caller.execute_project(project_name)
            print(f"\\n✓ Execution complete!")
            print(f"Status: {result.get('status')}")
            if 'result' in result:
                print(f"Result: {result['result']}")
        
        elif choice == "4":
            projects_input = input("Enter project names (comma-separated): ").strip()
            projects = [p.strip() for p in projects_input.split(",")]
            
            print(f"\\nExecuting {len(projects)} projects...")
            for project in projects:
                result = await caller.execute_project(project)
                print(f"  • {project}: {result.get('status')}")
        
        elif choice == "5":
            break

if __name__ == "__main__":
    asyncio.run(main())
'''

with open("execute_project.py", "w", encoding='utf-8') as f:
    f.write(caller_code)

print("✓ Part 11 complete!")
print("\n" + "="*70)
print("NOW YOUR PROJECTS CAN ACTUALLY EXECUTE!")
print("="*70)
print("\n🚀 TRY IT:")
print("  python execute_project.py")
print("\n💡 EXAMPLES:")
print("  • Execute: kryptomoster")
print("  • Execute: digital_shield")
print("  • Execute: arbitrage_scanner")
print("  • Batch: kryptomoster,arbitrage_scanner,market_mood")
print("="*70)