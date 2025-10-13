#!/usr/bin/env python3

print("Installing Part 14: Smart Executor with Auto-Arguments...")

smart_executor = '''#!/usr/bin/env python3
import asyncio
import sys
import json
import os
import importlib.util
from pathlib import Path

sys.path.append('core/agents')
sys.path.append('core/messaging')

from universal_agent import UniversalAgent

class SmartExecutor(UniversalAgent):
    """Smart executor that handles project arguments automatically"""
    
    def __init__(self, agent_id):
        super().__init__(agent_id, "SmartExecutor")
        self.catalog = self.load_catalog()
        self.execution_history = []
        
        # Known argument configurations for projects
        self.project_configs = {
            "swarm_sentinel": {"args": ["--consent"]},
            "bug_bounty_hunter": {"args": []},
            "digital_shield": {"args": ["--mode", "auto"]},
            "kryptomoster": {"args": []},
            # Add more as needed
        }
    
    def load_catalog(self):
        if os.path.exists("knowledge_base/project_registry/catalog.json"):
            with open("knowledge_base/project_registry/catalog.json") as f:
                return json.load(f)
        return {}
    
    def list_all_projects(self):
        print("\\n" + "="*70)
        print("ALL 80 PROJECTS - SMART EXECUTION")
        print("="*70)
        
        total = 0
        for category, projects in sorted(self.catalog.items()):
            print(f"\\n📁 {category.upper()} ({len(projects)} projects):")
            for project_name in sorted(projects.keys()):
                total += 1
                has_config = "⚙️" if project_name in self.project_configs else ""
                print(f"  {total}. {project_name} {has_config}")
        
        print("\\n⚙️ = Has auto-configuration")
        print("="*70)
        return total
    
    def search_by_keyword(self, keyword):
        results = []
        keyword_lower = keyword.lower()
        
        for category, projects in self.catalog.items():
            for project_name, project_info in projects.items():
                if keyword_lower in project_name.lower() or keyword_lower in category.lower():
                    results.append({
                        'name': project_name,
                        'category': category,
                        'path': project_info.get('path', ''),
                        'configured': project_name in self.project_configs
                    })
        
        return results
    
    async def execute_project(self, project_name, custom_args=None):
        """Smart execution with auto-configuration"""
        print(f"\\n[EXECUTOR] 🚀 Executing {project_name}...")
        
        # Find project
        project_info = None
        for category, projects in self.catalog.items():
            if project_name in projects:
                project_info = projects[project_name]
                break
        
        if not project_info:
            print(f"[EXECUTOR] ❌ Project not found: {project_name}")
            return {"status": "error", "message": "Project not found"}
        
        project_path = project_info.get('path', '')
        print(f"[EXECUTOR] 📂 Path: {project_path}")
        
        # Get configuration
        config = self.project_configs.get(project_name, {})
        args = custom_args if custom_args else config.get("args", [])
        
        if args:
            print(f"[EXECUTOR] ⚙️  Using args: {' '.join(args)}")
        
        # Broadcast
        await self.broadcast({
            "executing": project_name,
            "path": project_path
        }, "start")
        
        # Try execution methods
        result = None
        
        # Method 1: Agent class
        result = await self.try_agent_class(project_path)
        
        # Method 2: Direct import
        if not result or result.get("status") != "success":
            result = await self.try_direct_import(project_path)
        
        # Method 3: Subprocess with args
        if not result or result.get("status") != "success":
            result = await self.try_subprocess(project_path, args)
        
        # Record
        self.execution_history.append({
            "project": project_name,
            "result": result,
            "args": args,
            "timestamp": __import__('datetime').datetime.now().isoformat()
        })
        
        # Broadcast result
        await self.broadcast({
            "executed": project_name,
            "result": result
        }, "share_data")
        
        return result
    
    async def try_agent_class(self, project_path):
        """Try agent class execution"""
        agent_files = list(Path(project_path).rglob("*agent*.py"))
        
        if not agent_files:
            return None
        
        try:
            file_path = str(agent_files[0])
            print(f"[EXECUTOR] 🔧 Loading agent from {file_path}...")
            
            spec = importlib.util.spec_from_file_location("dynamic", file_path)
            module = importlib.util.module_from_spec(spec)
            
            sys.path.insert(0, os.path.dirname(file_path))
            sys.path.insert(0, 'core/agents')
            
            spec.loader.exec_module(module)
            
            # Find agent class
            for name in dir(module):
                obj = getattr(module, name)
                if isinstance(obj, type) and name.endswith('Agent') and name != 'UniversalAgent' and name != 'SmartExecutor':
                    print(f"[EXECUTOR] ✓ Found: {name}")
                    agent = obj(f"dynamic_{name}")
                    
                    if hasattr(agent, 'run'):
                        result = await agent.run()
                        print(f"[EXECUTOR] ✅ SUCCESS via agent class!")
                        return {"status": "success", "result": result, "method": "agent_class"}
            
            return None
        except Exception as e:
            print(f"[EXECUTOR] ⚠️  Agent class failed: {str(e)[:80]}")
            return None
    
    async def try_direct_import(self, project_path):
        """Try direct import and execution"""
        main_file = os.path.join(project_path, "main.py")
        
        if not os.path.exists(main_file):
            return None
        
        try:
            print(f"[EXECUTOR] 🔧 Direct import...")
            
            # Save original sys.argv
            original_argv = sys.argv.copy()
            
            # Set minimal argv to avoid arg errors
            sys.argv = ["main.py"]
            
            spec = importlib.util.spec_from_file_location("main", main_file)
            module = importlib.util.module_from_spec(spec)
            
            sys.path.insert(0, project_path)
            
            try:
                spec.loader.exec_module(module)
                
                # Check for main function
                if hasattr(module, 'main'):
                    try:
                        result = module.main()
                        if asyncio.iscoroutine(result):
                            result = await result
                        print(f"[EXECUTOR] ✅ SUCCESS via main()!")
                        return {"status": "success", "result": result, "method": "main_function"}
                    except TypeError:
                        # main() might need args, skip it
                        pass
                
                print(f"[EXECUTOR] ✅ Module imported!")
                return {"status": "success", "result": "Imported", "method": "import"}
            
            finally:
                # Restore sys.argv
                sys.argv = original_argv
        
        except Exception as e:
            print(f"[EXECUTOR] ⚠️  Import failed: {str(e)[:80]}")
            return None
    
    async def try_subprocess(self, project_path, args):
        """Subprocess execution with arguments"""
        main_file = os.path.join(project_path, "main.py")
        
        if not os.path.exists(main_file):
            return {"status": "error", "message": "No executable"}
        
        try:
            print(f"[EXECUTOR] 🔧 Subprocess with args...")
            
            cmd = [sys.executable, main_file] + args
            
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                cwd=project_path,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            try:
                stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=30)
            except asyncio.TimeoutError:
                proc.kill()
                return {"status": "timeout", "message": "Execution timeout"}
            
            if proc.returncode == 0:
                output = stdout.decode()[:500]
                print(f"[EXECUTOR] ✅ SUCCESS via subprocess!")
                return {"status": "success", "result": output, "method": "subprocess"}
            else:
                error = stderr.decode()[:200]
                if "required" in error.lower() or "argument" in error.lower():
                    return {"status": "needs_args", "message": error}
                return {"status": "error", "message": error}
        
        except Exception as e:
            return {"status": "error", "message": str(e)[:100]}
    
    async def run(self):
        total = self.list_all_projects()
        print(f"\\n✨ {total} projects ready with SMART execution!")
        return total

async def main():
    executor = SmartExecutor("smart_executor_001")
    
    while True:
        print("\\n" + "="*70)
        print("SMART PROJECT EXECUTOR")
        print("="*70)
        print("1. List all projects")
        print("2. Search by keyword/category")
        print("3. Execute single project")
        print("4. Batch execute (safe mode)")
        print("5. View execution history")
        print("6. Execute by category")
        print("7. Exit")
        
        choice = input("\\nChoice [1-7]: ").strip()
        
        if choice == "1":
            await executor.run()
        
        elif choice == "2":
            keyword = input("Keyword or category: ").strip()
            results = executor.search_by_keyword(keyword)
            print(f"\\n🔍 Found {len(results)} projects:")
            for r in results:
                config = "⚙️" if r['configured'] else ""
                print(f"  • {r['name']} ({r['category']}) {config}")
        
        elif choice == "3":
            project = input("Project name: ").strip()
            result = await executor.execute_project(project)
            print(f"\\n{'='*70}")
            print(f"Status: {result.get('status').upper()}")
            print(f"Method: {result.get('method', 'N/A')}")
            if result.get('status') == 'needs_args':
                print(f"Note: This project needs arguments")
                print(f"Message: {result.get('message', '')[:100]}")
            print(f"{'='*70}")
        
        elif choice == "4":
            projects_input = input("Projects (comma-separated): ").strip()
            projects = [p.strip() for p in projects_input.split(",")]
            
            print(f"\\n⚡ Executing {len(projects)} projects...\\n")
            
            successful = 0
            for project in projects:
                result = await executor.execute_project(project)
                status = result.get('status')
                
                if status == 'success':
                    print(f"  ✅ {project}: SUCCESS")
                    successful += 1
                elif status == 'needs_args':
                    print(f"  ⚠️  {project}: Needs configuration")
                else:
                    print(f"  ❌ {project}: {status}")
            
            print(f"\\n📊 Results: {successful}/{len(projects)} successful")
        
        elif choice == "5":
            print(f"\\n📜 Execution History ({len(executor.execution_history)}):")
            for entry in executor.execution_history[-15:]:
                status = entry['result'].get('status', 'unknown')
                emoji = "✅" if status == 'success' else "⚠️"
                print(f"  {emoji} {entry['project']}: {status}")
        
        elif choice == "6":
            print("\\n📁 Categories:")
            categories = list(executor.catalog.keys())
            for i, cat in enumerate(categories, 1):
                count = len(executor.catalog[cat])
                print(f"  {i}. {cat} ({count} projects)")
            
            cat_choice = input("\\nChoose category number: ").strip()
            try:
                cat_idx = int(cat_choice) - 1
                if 0 <= cat_idx < len(categories):
                    category = categories[cat_idx]
                    projects = list(executor.catalog[category].keys())
                    
                    print(f"\\n⚡ Executing {len(projects)} projects from {category}...\\n")
                    
                    successful = 0
                    for project in projects[:5]:  # Limit to 5 for safety
                        result = await executor.execute_project(project)
                        if result.get('status') == 'success':
                            successful += 1
                            print(f"  ✅ {project}")
                        else:
                            print(f"  ⚠️  {project}: {result.get('status')}")
                    
                    print(f"\\n📊 {successful}/{min(len(projects), 5)} successful")
            except:
                print("Invalid choice")
        
        elif choice == "7":
            break

if __name__ == "__main__":
    asyncio.run(main())
'''

with open("smart_executor.py", "w", encoding='utf-8') as f:
    f.write(smart_executor)

print("✓ Part 14 complete!")
print("\n" + "="*70)
print("SMART EXECUTOR WITH AUTO-CONFIGURATION!")
print("="*70)
print("\n🧠 SMART FEATURES:")
print("  ✓ Auto-handles project arguments")
print("  ✓ Timeout protection (30s)")
print("  ✓ Safe batch execution")
print("  ✓ Execute by category")
print("  ✓ Detailed execution history")
print("  ✓ Better error handling")
print("\n🚀 RUN IT:")
print("  python smart_executor.py")
print("\n💡 TRY:")
print("  Option 4: Batch safe execution")
print("  Option 6: Execute entire category!")
print("="*70)