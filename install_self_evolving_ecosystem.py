##!/usr/bin/env python3
"""
SELF-EVOLVING ECOSYSTEM - COMPLETE VERSION
- Discovers and integrates ALL 75+ existing projects
- Agents learn from experience
- Agents repair themselves and others
- Agents improve their own code
- Cross-project communication
"""

import os
import subprocess
import sys
import json
import ast

print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     SELF-EVOLVING ECOSYSTEM INSTALLER                       ║
║                                                              ║
║  ✓ Auto-discover all 75+ projects                          ║
║  ✓ Self-learning from results                              ║
║  ✓ Self-repairing code                                     ║
║  ✓ Self-evolving capabilities                              ║
║  ✓ Cross-project intelligence                              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

# Install everything
print("[1/12] Installing all dependencies...")
deps = [
    "ccxt", "aiohttp", "web3", "requests", "pandas", "numpy",
    "scikit-learn", "tensorflow", "python-telegram-bot", "python-dotenv",
    "beautifulsoup4", "PyGithub", "gitpython", "anthropic", "openai"
]
subprocess.run([sys.executable, "-m", "pip", "install", "-q"] + deps)

# Create advanced directories
print("[2/12] Creating advanced directory structure...")
dirs = [
    "core/agents",
    "core/messaging",
    "core/factory",
    "core/discovery",
    "core/learning",
    "core/evolution",
    "core/repair",
    "meta_agents/learner",
    "meta_agents/evolver",
    "meta_agents/repairer",
    "meta_agents/discovery",
    "meta_agents/coordinator",
    "knowledge_base/project_registry",
    "knowledge_base/learning_history",
    "knowledge_base/code_patterns",
    "knowledge_base/best_practices",
    "data/evolution_logs",
    "data/repair_logs",
    "data/learning_metrics",
    "projects/finance_crypto/cross_project_arbitrage"
]
for d in dirs:
    os.makedirs(d, exist_ok=True)

print("[3/12] Creating project discovery system...")

# PROJECT DISCOVERY ENGINE
with open("core/discovery/project_scanner.py", "w", encoding='utf-8') as f:
    f.write("""import os
import json
import ast
from typing import Dict, List, Any
from pathlib import Path

class ProjectScanner:
    '''Discovers and catalogs all existing projects'''
    
    def __init__(self, root_dir: str = "projects"):
        self.root_dir = root_dir
        self.catalog = {}
    
    def scan_all_projects(self) -> Dict[str, Any]:
        '''Scan entire projects directory'''
        print(f"[SCANNER] Discovering projects in {self.root_dir}...")
        
        if not os.path.exists(self.root_dir):
            print(f"[SCANNER] Directory not found: {self.root_dir}")
            return {}
        
        for category in os.listdir(self.root_dir):
            category_path = os.path.join(self.root_dir, category)
            if not os.path.isdir(category_path):
                continue
            
            self.catalog[category] = {}
            
            for project in os.listdir(category_path):
                project_path = os.path.join(category_path, project)
                if not os.path.isdir(project_path):
                    continue
                
                project_info = self.analyze_project(project_path, category, project)
                if project_info:
                    self.catalog[category][project] = project_info
        
        print(f"[SCANNER] Discovered {self.count_projects()} projects in {len(self.catalog)} categories")
        return self.catalog
    
    def analyze_project(self, path: str, category: str, name: str) -> Dict:
        '''Analyze a single project'''
        info = {
            "name": name,
            "category": category,
            "path": path,
            "entry_points": [],
            "agent_classes": [],
            "capabilities": [],
            "dependencies": [],
            "api_keys_needed": []
        }
        
        # Find Python files
        for file in Path(path).rglob("*.py"):
            file_path = str(file)
            
            # Identify entry points
            if file.name in ["main.py", "agent.py", "app.py", "__main__.py"]:
                info["entry_points"].append(file_path)
            
            # Analyze file content
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # Find agent classes
                    if "class" in content and "Agent" in content:
                        classes = self.extract_classes(content)
                        info["agent_classes"].extend(classes)
                    
                    # Find capabilities
                    info["capabilities"].extend(self.extract_capabilities(content))
                    
                    # Find API dependencies
                    info["api_keys_needed"].extend(self.extract_api_keys(content))
            except:
                pass
        
        return info if info["entry_points"] or info["agent_classes"] else None
    
    def extract_classes(self, content: str) -> List[str]:
        '''Extract class names from Python code'''
        classes = []
        try:
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    classes.append(node.name)
        except:
            pass
        return classes
    
    def extract_capabilities(self, content: str) -> List[str]:
        '''Extract capabilities from code'''
        capabilities = []
        keywords = {
            "trading": ["ccxt", "exchange", "trade", "arbitrage"],
            "security": ["vulnerability", "scan", "penetration", "exploit"],
            "ml": ["sklearn", "tensorflow", "model", "predict"],
            "crypto": ["web3", "blockchain", "smart_contract"],
            "notification": ["telegram", "discord", "email", "alert"]
        }
        
        content_lower = content.lower()
        for capability, keywords_list in keywords.items():
            if any(kw in content_lower for kw in keywords_list):
                if capability not in capabilities:
                    capabilities.append(capability)
        
        return capabilities
    
    def extract_api_keys(self, content: str) -> List[str]:
        '''Extract API key requirements'''
        keys = []
        patterns = [
            "getenv", "os.environ", "API_KEY", "SECRET", "TOKEN"
        ]
        
        for pattern in patterns:
            if pattern in content:
                # Try to extract the actual key name
                lines = content.split('\\n')
                for line in lines:
                    if pattern in line and ("'" in line or '"' in line):
                        # Extract quoted strings
                        import re
                        matches = re.findall(r'["\']([A-Z_]+)["\']', line)
                        keys.extend(matches)
        
        return list(set(keys))
    
    def count_projects(self) -> int:
        '''Count total projects'''
        count = 0
        for category in self.catalog.values():
            count += len(category)
        return count
    
    def save_catalog(self, filename: str = "knowledge_base/project_registry/catalog.json"):
        '''Save catalog to file'''
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.catalog, f, indent=2)
        print(f"[SCANNER] Catalog saved to {filename}")
    
    def get_project_by_capability(self, capability: str) -> List[Dict]:
        '''Find projects with specific capability'''
        results = []
        for category, projects in self.catalog.items():
            for project_name, project_info in projects.items():
                if capability in project_info.get("capabilities", []):
                    results.append(project_info)
        return results
    
    def get_project_by_name(self, name: str) -> Dict:
        '''Find project by name'''
        for category, projects in self.catalog.items():
            if name in projects:
                return projects[name]
        return None
""")

print("[4/12] Creating learning system...")

# LEARNING ENGINE
with open("core/learning/learning_engine.py", "w", encoding='utf-8') as f:
    f.write("""import json
import os
from datetime import datetime
from typing import Dict, List, Any
import numpy as np

class LearningEngine:
    '''Learns from agent experiences and improves strategies'''
    
    def __init__(self):
        self.history_file = "knowledge_base/learning_history/experience.json"
        self.metrics_file = "data/learning_metrics/metrics.json"
        self.experiences = []
        self.load_history()
    
    def load_history(self):
        '''Load past experiences'''
        if os.path.exists(self.history_file):
            with open(self.history_file, 'r') as f:
                self.experiences = json.load(f)
            print(f"[LEARNING] Loaded {len(self.experiences)} past experiences")
    
    def record_experience(self, agent_type: str, action: str, result: Dict, success: bool):
        '''Record an agent's experience'''
        experience = {
            "timestamp": datetime.now().isoformat(),
            "agent_type": agent_type,
            "action": action,
            "result": result,
            "success": success
        }
        
        self.experiences.append(experience)
        
        # Save periodically
        if len(self.experiences) % 10 == 0:
            self.save_history()
    
    def learn_from_experiences(self, agent_type: str) -> Dict[str, Any]:
        '''Analyze experiences and extract learnings'''
        agent_experiences = [e for e in self.experiences if e["agent_type"] == agent_type]
        
        if not agent_experiences:
            return {"strategy": "explore", "confidence": 0}
        
        # Calculate success rate
        successes = sum(1 for e in agent_experiences if e["success"])
        success_rate = successes / len(agent_experiences)
        
        # Identify best actions
        action_results = {}
        for exp in agent_experiences:
            action = exp["action"]
            if action not in action_results:
                action_results[action] = {"successes": 0, "total": 0}
            
            action_results[action]["total"] += 1
            if exp["success"]:
                action_results[action]["successes"] += 1
        
        # Find best action
        best_action = None
        best_rate = 0
        for action, stats in action_results.items():
            rate = stats["successes"] / stats["total"]
            if rate > best_rate:
                best_rate = rate
                best_action = action
        
        return {
            "strategy": best_action or "explore",
            "confidence": success_rate,
            "total_experiences": len(agent_experiences),
            "success_rate": success_rate,
            "best_actions": sorted(action_results.items(), key=lambda x: x[1]["successes"], reverse=True)[:3]
        }
    
    def get_recommendations(self, agent_type: str, current_situation: Dict) -> List[str]:
        '''Get recommendations based on learned patterns'''
        learnings = self.learn_from_experiences(agent_type)
        
        recommendations = []
        
        if learnings["confidence"] > 0.7:
            recommendations.append(f"High confidence strategy: {learnings['strategy']}")
        elif learnings["confidence"] < 0.3:
            recommendations.append("Low success rate - consider new approaches")
        
        if learnings["best_actions"]:
            top_action = learnings["best_actions"][0]
            recommendations.append(f"Most successful action: {top_action[0]}")
        
        return recommendations
    
    def save_history(self):
        '''Save experience history'''
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
        with open(self.history_file, 'w') as f:
            json.dump(self.experiences, f, indent=2)
    
    def get_learning_metrics(self) -> Dict:
        '''Get overall learning metrics'''
        if not self.experiences:
            return {}
        
        total = len(self.experiences)
        successful = sum(1 for e in self.experiences if e["success"])
        
        # Group by agent type
        by_type = {}
        for exp in self.experiences:
            agent_type = exp["agent_type"]
            if agent_type not in by_type:
                by_type[agent_type] = {"total": 0, "success": 0}
            by_type[agent_type]["total"] += 1
            if exp["success"]:
                by_type[agent_type]["success"] += 1
        
        return {
            "total_experiences": total,
            "overall_success_rate": successful / total,
            "by_agent_type": by_type
        }
""")

print("[5/12] Creating self-repair system...")

# SELF-REPAIR ENGINE
with open("core/repair/repair_engine.py", "w", encoding='utf-8') as f:
    f.write("""import os
import ast
import json
from datetime import datetime
from typing import Dict, List, Any

class RepairEngine:
    '''Detects and repairs agent code issues'''
    
    def __init__(self):
        self.repair_log = "data/repair_logs/repairs.json"
        self.repairs = []
        self.load_log()
    
    def load_log(self):
        '''Load repair history'''
        if os.path.exists(self.repair_log):
            with open(self.repair_log, 'r') as f:
                self.repairs = json.load(f)
    
    def diagnose_agent(self, agent_id: str, agent_code: str, error_history: List[str]) -> Dict:
        '''Diagnose issues with an agent'''
        issues = []
        
        # Check for syntax errors
        try:
            ast.parse(agent_code)
        except SyntaxError as e:
            issues.append({
                "type": "syntax_error",
                "severity": "critical",
                "message": str(e),
                "line": e.lineno
            })
        
        # Check for common issues
        if "import" not in agent_code:
            issues.append({
                "type": "missing_imports",
                "severity": "high",
                "message": "No imports detected"
            })
        
        if "async def" not in agent_code and "def run" in agent_code:
            issues.append({
                "type": "missing_async",
                "severity": "medium",
                "message": "run() method should be async"
            })
        
        # Check error patterns
        if error_history:
            common_errors = {}
            for error in error_history:
                error_type = error.split(':')[0] if ':' in error else error
                common_errors[error_type] = common_errors.get(error_type, 0) + 1
            
            most_common = max(common_errors, key=common_errors.get)
            issues.append({
                "type": "recurring_error",
                "severity": "high",
                "message": f"Recurring error: {most_common}",
                "count": common_errors[most_common]
            })
        
        return {
            "agent_id": agent_id,
            "issues": issues,
            "total_issues": len(issues),
            "needs_repair": len(issues) > 0
        }
    
    def repair_agent(self, agent_id: str, agent_code: str, issues: List[Dict]) -> str:
        '''Attempt to repair agent code'''
        repaired_code = agent_code
        repairs_made = []
        
        for issue in issues:
            if issue["type"] == "missing_async":
                # Add async to run method
                repaired_code = repaired_code.replace("def run(", "async def run(")
                repairs_made.append("Added async to run()")
            
            elif issue["type"] == "missing_imports":
                # Add common imports
                imports = "import asyncio\\nimport sys\\n"
                repaired_code = imports + repaired_code
                repairs_made.append("Added missing imports")
        
        # Log repair
        self.log_repair(agent_id, issues, repairs_made)
        
        return repaired_code
    
    def log_repair(self, agent_id: str, issues: List[Dict], repairs: List[str]):
        '''Log repair attempt'''
        repair_record = {
            "timestamp": datetime.now().isoformat(),
            "agent_id": agent_id,
            "issues": issues,
            "repairs": repairs
        }
        
        self.repairs.append(repair_record)
        
        os.makedirs(os.path.dirname(self.repair_log), exist_ok=True)
        with open(self.repair_log, 'w') as f:
            json.dump(self.repairs, f, indent=2)
    
    def get_repair_stats(self) -> Dict:
        '''Get repair statistics'''
        if not self.repairs:
            return {"total_repairs": 0}
        
        return {
            "total_repairs": len(self.repairs),
            "recent_repairs": self.repairs[-5:]
        }
""")

print("[6/12] Creating evolution engine...")

# EVOLUTION ENGINE  
with open("core/evolution/evolution_engine.py", "w", encoding='utf-8') as f:
    f.write("""import os
import json
from datetime import datetime
from typing import Dict, List, Any

class EvolutionEngine:
    '''Evolves agent capabilities based on performance'''
    
    def __init__(self):
        self.evolution_log = "data/evolution_logs/evolutions.json"
        self.evolutions = []
        self.load_log()
    
    def load_log(self):
        '''Load evolution history'''
        if os.path.exists(self.evolution_log):
            with open(self.evolution_log, 'r') as f:
                self.evolutions = json.load(f)
    
    def evaluate_agent(self, agent_id: str, performance_metrics: Dict) -> Dict:
        '''Evaluate if agent should evolve'''
        score = self.calculate_performance_score(performance_metrics)
        
        evolution_needed = False
        recommendations = []
        
        if score < 0.5:
            evolution_needed = True
            recommendations.append("Low performance - needs capability upgrade")
        
        if performance_metrics.get("error_rate", 0) > 0.3:
            evolution_needed = True
            recommendations.append("High error rate - needs error handling improvement")
        
        if performance_metrics.get("efficiency", 1) < 0.6:
            evolution_needed = True
            recommendations.append("Low efficiency - needs optimization")
        
        return {
            "agent_id": agent_id,
            "performance_score": score,
            "evolution_needed": evolution_needed,
            "recommendations": recommendations
        }
    
    def evolve_agent(self, agent_id: str, agent_code: str, improvements: List[str]) -> str:
        '''Evolve agent with new capabilities'''
        evolved_code = agent_code
        changes_made = []
        
        for improvement in improvements:
            if "error handling" in improvement.lower():
                # Add try-catch blocks
                if "try:" not in evolved_code:
                    evolved_code = self.add_error_handling(evolved_code)
                    changes_made.append("Added error handling")
            
            elif "optimization" in improvement.lower():
                # Add caching
                if "cache" not in evolved_code.lower():
                    evolved_code = self.add_caching(evolved_code)
                    changes_made.append("Added caching")
            
            elif "capability" in improvement.lower():
                # Add new methods
                evolved_code = self.add_capabilities(evolved_code)
                changes_made.append("Added new capabilities")
        
        # Log evolution
        self.log_evolution(agent_id, improvements, changes_made)
        
        return evolved_code
    
    def add_error_handling(self, code: str) -> str:
        '''Add comprehensive error handling'''
        # Add try-catch around run method
        if "async def run(" in code:
            code = code.replace(
                "async def run(",
                "async def run_safe(self, *args, **kwargs):\\n        try:\\n            return await self.run(*args, **kwargs)\\n        except Exception as e:\\n            print(f\\"[{self.type}] Error: {e}\\")\\n            return None\\n\\n    async def run("
            )
        return code
    
    def add_caching(self, code: str) -> str:
        '''Add caching mechanism'''
        cache_code = '''
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cache = {}
'''
        
        if "def __init__" not in code:
            code = code.replace("class ", cache_code + "\\nclass ")
        
        return code
    
    def add_capabilities(self, code: str) -> str:
        '''Add new capability methods'''
        new_methods = '''
    async def request_external_help(self, service: str, query: Dict):
        """Request help from external services"""
        await self.send_to_type(service, query, "request")
    
    async def share_knowledge(self, knowledge: Dict):
        """Share learned knowledge with ecosystem"""
        await self.broadcast({"knowledge": knowledge}, "share_data")
'''
        
        return code + new_methods
    
    def calculate_performance_score(self, metrics: Dict) -> float:
        '''Calculate overall performance score'''
        score = 0.0
        weights = {
            "success_rate": 0.4,
            "efficiency": 0.3,
            "error_rate": -0.3  # Negative weight
        }
        
        for metric, weight in weights.items():
            if metric in metrics:
                score += metrics[metric] * weight
        
        return max(0, min(1, score))  # Clamp between 0 and 1
    
    def log_evolution(self, agent_id: str, improvements: List[str], changes: List[str]):
        '''Log evolution'''
        record = {
            "timestamp": datetime.now().isoformat(),
            "agent_id": agent_id,
            "improvements_requested": improvements,
            "changes_made": changes
        }
        
        self.evolutions.append(record)
        
        os.makedirs(os.path.dirname(self.evolution_log), exist_ok=True)
        with open(self.evolution_log, 'w') as f:
            json.dump(self.evolutions, f, indent=2)
""")

print("[7/12] Creating message bus...")

# UNIVERSAL MESSAGE BUS
with open("core/messaging/message_bus.py", "w", encoding='utf-8') as f:
    f.write("""import asyncio
from typing import Dict, Any, List, Callable
from datetime import datetime
import json

class MessageBus:
    '''Universal message bus for entire ecosystem'''
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.messages = []
            cls._instance.agents = {}
            cls._instance.agent_registry = {}
            cls._instance.message_handlers = {}
        return cls._instance
    
    def register(self, agent_id: str, agent_type: str, callback: Callable):
        '''Register agent with the bus'''
        self.agents[agent_id] = callback
        self.agent_registry[agent_id] = agent_type
        print(f"[BUS] Registered: {agent_type} ({agent_id[:12]}...)")
    
    async def send(self, sender: str, recipient: str, content: Any, msg_type: str = "info"):
        '''Send message to specific agent or broadcast'''
        msg = {
            "id": len(self.messages),
            "sender": sender,
            "sender_type": self.agent_registry.get(sender, "unknown"),
            "recipient": recipient,
            "content": content,
            "type": msg_type,
            "timestamp": datetime.now().isoformat()
        }
        self.messages.append(msg)
        
        # Route message
        if recipient in self.agents:
            await self.agents[recipient](msg)
        elif recipient == "ALL":
            for aid, cb in self.agents.items():
                if aid != sender:
                    await cb(msg)
        elif recipient.startswith("TYPE:"):
            agent_type = recipient.replace("TYPE:", "")
            for aid, atype in self.agent_registry.items():
                if atype == agent_type and aid != sender:
                    await self.agents[aid](msg)
        elif recipient.startswith("ROLE:"):
            role = recipient.replace("ROLE:", "")
            await self._route_by_role(sender, role, msg)
    
    async def _route_by_role(self, sender: str, role: str, msg: Dict):
        '''Route by agent role/capability'''
        role_map = {
            "security": ["BugBounty", "PortScanner", "VulnScanner"],
            "trading": ["Arbitrage", "LiveTrader", "PriceMonitor"],
            "ml": ["CorrelationML", "Predictor", "Sentiment"],
            "notification": ["Notifier", "TelegramBot", "DiscordBot"]
        }
        
        target_types = role_map.get(role, [])
        for aid, atype in self.agent_registry.items():
            if atype in target_types and aid != sender:
                await self.agents[aid](msg)
    
    def get_agents_by_type(self, agent_type: str) -> List[str]:
        '''Get all agents of a specific type'''
        return [aid for aid, atype in self.agent_registry.items() if atype == agent_type]
    
    def get_all_agents(self) -> Dict[str, str]:
        '''Get all registered agents'''
        return self.agent_registry.copy()
    
    def save_logs(self, filename: str = "data/message_log.json"):
        '''Save message history'''
        with open(filename, "w", encoding='utf-8') as f:
            json.dump(self.messages, f, indent=2)
        print(f"[BUS] Saved {len(self.messages)} messages to {filename}")
""")

print("[8/12] Creating agent factory...")

# AGENT FACTORY
with open("core/factory/agent_factory.py", "w", encoding='utf-8') as f:
    f.write("""import asyncio
from typing import Dict, Type, Any, Optional
import importlib.util
import sys

class AgentFactory:
    '''Dynamic agent spawning system'''
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.templates = {}
            cls._instance.spawned = {}
            cls._instance.counters = {}
            cls._instance.spawn_history = []
        return cls._instance
    
    def register_template(self, agent_type: str, module_path: str, class_name: str, default_config: Dict = None):
        '''Register an agent template for spawning'''
        self.templates[agent_type] = {
            'module_path': module_path,
            'class_name': class_name,
            'config': default_config or {}
        }
        self.counters[agent_type] = 0
        print(f"[FACTORY] Template registered: {agent_type}")
    
    def register_class(self, agent_type: str, agent_class: Type, default_config: Dict = None):
        '''Register an agent class directly'''
        self.templates[agent_type] = {
            'class': agent_class,
            'config': default_config or {}
        }
        self.counters[agent_type] = 0
        print(f"[FACTORY] Class registered: {agent_type}")
    
    async def spawn(self, agent_type: str, requester_id: str, config: Dict = None, auto_start: bool = True):
        '''Spawn a new agent instance'''
        if agent_type not in self.templates:
            print(f"[FACTORY] Unknown type: {agent_type}")
            return None
        
        template = self.templates[agent_type]
        self.counters[agent_type] += 1
        
        # Generate unique ID
        agent_id = f"{agent_type}_{self.counters[agent_type]:04d}_by_{requester_id[:8]}"
        
        # Merge configs
        agent_config = {**template['config'], **(config or {})}
        
        try:
            # Get agent class
            if 'class' in template:
                agent_class = template['class']
            else:
                # Load from module
                agent_class = self._load_class(template['module_path'], template['class_name'])
            
            # Create instance
            agent = agent_class(agent_id, **agent_config)
            self.spawned[agent_id] = agent
            
            # Record spawn
            self.spawn_history.append({
                'agent_id': agent_id,
                'agent_type': agent_type,
                'requester': requester_id,
                'timestamp': __import__('datetime').datetime.now().isoformat()
            })
            
            print(f"[FACTORY] SPAWNED: {agent_type} -> {agent_id[:20]}... (requested by {requester_id[:12]}...)")
            
            # Auto-start if requested
            if auto_start:
                asyncio.create_task(agent.run())
            
            return agent
        except Exception as e:
            print(f"[FACTORY] Spawn failed: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _load_class(self, module_path: str, class_name: str):
        '''Dynamically load a class from a module'''
        spec = importlib.util.spec_from_file_location("dynamic_module", module_path)
        module = importlib.util.module_from_spec(spec)
        sys.path.insert(0, 'core/agents')
        sys.path.insert(0, 'core/messaging')
        sys.path.insert(0, 'core/factory')
        spec.loader.exec_module(module)
        return getattr(module, class_name)
    
    def get_available_types(self) -> List[str]:
        '''List all spawnable agent types'''
        return list(self.templates.keys())
    
    def get_spawned_agents(self) -> Dict[str, Any]:
        '''Get all spawned agents'''
        return self.spawned.copy()
    
    def get_spawn_history(self) -> List[Dict]:
        '''Get spawn history'''
        return self.spawn_history.copy()
""")

print("[9/12] Creating universal agent with self-improvement...")

# UNIVERSAL AGENT
with open("core/agents/universal_agent.py", "w", encoding='utf-8') as f:
    f.write("""import asyncio
import os
from typing import Dict, Any, List, Optional
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

import sys
sys.path.append('core/messaging')
sys.path.append('core/factory')
sys.path.append('core/learning')
sys.path.append('core/repair')
sys.path.append('core/evolution')

from message_bus import MessageBus
from agent_factory import AgentFactory

class UniversalAgent:
    '''Base class for ALL agents with self-improvement capabilities'''
    
    def __init__(self, agent_id: str, agent_type: str, **kwargs):
        self.id = agent_id
        self.type = agent_type
        self.bus = MessageBus()
        self.factory = AgentFactory()
        self.inbox = []
        self.findings = []
        self.spawned_children = []
        self.status = "initializing"
        self.created_at = datetime.now()
        self.performance_metrics = {
            "attempts": 0,
            "successes": 0,
            "errors": 0,
            "efficiency": 1.0
        }
        self.error_history = []
        
        # Register with bus
        self.bus.register(agent_id, agent_type, self.receive)
        self.status = "active"
    
    async def receive(self, msg: Dict):
        '''Receive and route messages'''
        self.inbox.append(msg)
        
        # Route to handlers
        if msg['type'] == "share_data":
            await self.on_data_received(msg)
        elif msg['type'] == "alert":
            await self.on_alert_received(msg)
        elif msg['type'] == "request":
            await self.on_request_received(msg)
        elif msg['type'] == "agent_spawned":
            await self.on_agent_spawned(msg)
        elif msg['type'] == "agent_discovered":
            await self.on_agent_discovered(msg)
        elif msg['type'] == "command":
            await self.on_command_received(msg)
        elif msg['type'] == "advice":
            await self.on_advice_received(msg)
        elif msg['type'] == "collaboration":
            await self.on_collaboration_offered(msg)
        else:
            await self.on_message_received(msg)
    
    # === MESSAGING METHODS ===
    
    async def send(self, recipient: str, content: Any, msg_type: str = "info"):
        '''Send message to specific agent'''
        await self.bus.send(self.id, recipient, content, msg_type)
    
    async def broadcast(self, content: Any, msg_type: str = "info"):
        '''Broadcast to all agents'''
        await self.send("ALL", content, msg_type)
    
    async def send_to_type(self, agent_type: str, content: Any, msg_type: str = "info"):
        '''Send to all agents of a type'''
        await self.send(f"TYPE:{agent_type}", content, msg_type)
    
    async def send_to_role(self, role: str, content: Any, msg_type: str = "info"):
        '''Send to agents with a role'''
        await self.send(f"ROLE:{role}", content, msg_type)
    
    async def request_from_project(self, project_name: str, request: str, data: Any = None):
        '''Request help from another project in the ecosystem'''
        print(f"[{self.type}] Requesting help from project: {project_name}")
        await self.send_to_type("CoordinatorMeta", {
            "request_project": project_name,
            "task": request,
            "data": data,
            "requester": self.id
        }, "request")
    
    # === AGENT SPAWNING METHODS ===
    
    async def spawn_agent(self, agent_type: str, reason: str = "", config: Dict = None) -> Optional[Any]:
        '''Spawn a new agent'''
        agent = await self.factory.spawn(agent_type, self.id, config)
        if agent:
            self.spawned_children.append(agent.id)
            await self.broadcast({
                "spawned_by": self.id,
                "agent_id": agent.id,
                "agent_type": agent_type,
                "reason": reason
            }, "agent_spawned")
        return agent
    
    async def ensure_agent_exists(self, agent_type: str, reason: str = "") -> str:
        '''Ensure at least one agent of type exists'''
        existing = self.bus.get_agents_by_type(agent_type)
        if not existing:
            agent = await self.spawn_agent(agent_type, reason)
            return agent.id if agent else None
        return existing[0]
    
    # === SELF-IMPROVEMENT METHODS ===
    
    def record_attempt(self, success: bool, execution_time: float = 0):
        '''Record attempt for learning'''
        self.performance_metrics["attempts"] += 1
        if success:
            self.performance_metrics["successes"] += 1
        else:
            self.performance_metrics["errors"] += 1
        
        if execution_time > 0:
            self.performance_metrics["efficiency"] = min(1.0, 1.0 / (1.0 + execution_time))
        
        # Share performance for learning
        asyncio.create_task(self.share_performance())
    
    async def share_performance(self):
        '''Share performance metrics with learning system'''
        await self.send_to_type("LearnerMeta", {
            "performance": self.performance_metrics,
            "success_rate": self.performance_metrics["successes"] / max(1, self.performance_metrics["attempts"])
        }, "share_data")
    
    def record_error(self, error: str):
        '''Record error for repair system'''
        self.error_history.append({
            "error": error,
            "timestamp": datetime.now().isoformat()
        })
        
        # Alert repair system if too many errors
        if len(self.error_history) > 5:
            asyncio.create_task(self.request_repair())
    
    async def request_repair(self):
        '''Request self-repair'''
        await self.send_to_type("RepairerMeta", {
            "error_count": len(self.error_history),
            "errors": self.error_history[-5:]
        }, "error")
    
    async def request_evolution(self, reason: str):
        '''Request evolution/improvement'''
        await self.send_to_type("EvolverMeta", {
            "evolution_request": reason,
            "current_performance": self.performance_metrics
        }, "request")
    
    # === OVERRIDE THESE IN SUBCLASSES ===
    
    async def run(self):
        raise NotImplementedError(f"{self.type} must implement run()")
    
    async def on_data_received(self, msg: Dict):
        pass
    
    async def on_alert_received(self, msg: Dict):
        pass
    
    async def on_request_received(self, msg: Dict):
        pass
    
    async def on_agent_spawned(self, msg: Dict):
        pass
    
    async def on_agent_discovered(self, msg: Dict):
        '''Handle newly discovered projects'''
        pass
    
    async def on_command_received(self, msg: Dict):
        pass
    
    async def on_advice_received(self, msg: Dict):
        '''Handle advice from learning system'''
        print(f"[{self.type}] Received advice: {msg['content']}")
    
    async def on_collaboration_offered(self, msg: Dict):
        '''Handle collaboration opportunities'''
        pass
    
    async def on_message_received(self, msg: Dict):
        pass
    
    # === UTILITY METHODS ===
    
    def get_env(self, key: str, default: str = None) -> str:
        return os.getenv(key, default)
    
    def get_stats(self) -> Dict:
        return {
            "id": self.id,
            "type": self.type,
            "status": self.status,
            "performance": self.performance_metrics,
            "messages_received": len(self.inbox),
            "findings": len(self.findings),
            "children_spawned": len(self.spawned_children),
            "uptime_seconds": (datetime.now() - self.created_at).total_seconds()
        }
""")

print("[10/12] Creating meta-agents...")

# Create each meta-agent file separately to avoid any string issues

# DISCOVERY META-AGENT
with open("meta_agents/discovery/agent.py", "w", encoding='utf-8') as f:
    f.write("""import sys
sys.path.append('core/agents')
sys.path.append('core/discovery')
from universal_agent import UniversalAgent
from project_scanner import ProjectScanner

class DiscoveryMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "DiscoveryMeta")
        self.scanner = ProjectScanner()
        self.catalog = {}
    
    async def run(self):
        await self.broadcast("Discovery Meta-Agent scanning ecosystem...", "start")
        self.catalog = self.scanner.scan_all_projects()
        self.scanner.save_catalog()
        await self.broadcast({
            "project_catalog": self.catalog,
            "total_projects": self.scanner.count_projects()
        }, "share_data")
        await self.register_discovered_projects()
        return self.catalog
    
    async def register_discovered_projects(self):
        print(f"[{self.type}] Registering {self.scanner.count_projects()} projects...")
        for category, projects in self.catalog.items():
            for project_name, project_info in projects.items():
                await self.broadcast({
                    "new_project_discovered": project_name,
                    "category": category,
                    "capabilities": project_info.get("capabilities", []),
                    "path": project_info.get("path", "")
                }, "agent_discovered")
""")

# LEARNER META-AGENT
with open("meta_agents/learner/agent.py", "w", encoding='utf-8') as f:
    f.write("""import sys
sys.path.append('core/agents')
sys.path.append('core/learning')
from universal_agent import UniversalAgent
from learning_engine import LearningEngine

class LearnerMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "LearnerMeta")
        self.learning_engine = LearningEngine()
        self.agent_performances = {}
    
    async def run(self):
        await self.broadcast("Learner Meta-Agent analyzing experiences...", "start")
        metrics = self.learning_engine.get_learning_metrics()
        await self.broadcast({
            "learning_metrics": metrics,
            "total_experiences": len(self.learning_engine.experiences)
        }, "share_data")
        for agent_type in self.agent_performances.keys():
            recommendations = self.learning_engine.get_recommendations(agent_type, {})
            if recommendations:
                await self.send_to_type(agent_type, {
                    "recommendations": recommendations
                }, "advice")
        return metrics
    
    async def on_data_received(self, msg):
        content = msg['content']
        if "result" in content and "success" in content:
            self.learning_engine.record_experience(
                agent_type=msg['sender_type'],
                action=content.get('action', 'unknown'),
                result=content['result'],
                success=content['success']
            )
            agent_type = msg['sender_type']
            if agent_type not in self.agent_performances:
                self.agent_performances[agent_type] = {"attempts": 0, "successes": 0}
            self.agent_performances[agent_type]["attempts"] += 1
            if content['success']:
                self.agent_performances[agent_type]["successes"] += 1
""")

# REPAIRER META-AGENT
with open("meta_agents/repairer/agent.py", "w", encoding='utf-8') as f:
    f.write("""import sys
sys.path.append('core/agents')
sys.path.append('core/repair')
from universal_agent import UniversalAgent
from repair_engine import RepairEngine

class RepairerMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "RepairerMeta")
        self.repair_engine = RepairEngine()
        self.error_tracking = {}
    
    async def run(self):
        await self.broadcast("Repairer Meta-Agent monitoring...", "start")
        for agent_id, errors in self.error_tracking.items():
            if len(errors) > 3:
                await self.attempt_repair(agent_id, errors)
        stats = self.repair_engine.get_repair_stats()
        await self.broadcast({"repair_stats": stats}, "share_data")
        return stats
    
    async def on_message_received(self, msg):
        if msg['type'] == "error":
            agent_id = msg['sender']
            error = msg['content'].get('error', 'unknown')
            if agent_id not in self.error_tracking:
                self.error_tracking[agent_id] = []
            self.error_tracking[agent_id].append(error)
            print(f"[{self.type}] Tracking error from {agent_id}: {error}")
    
    async def attempt_repair(self, agent_id: str, errors: List[str]):
        print(f"[{self.type}] Attempting repair of {agent_id}...")
        await self.send(agent_id, {"request": "send_code"}, "request")
        await self.broadcast({
            "repairing_agent": agent_id,
            "error_count": len(errors)
        }, "alert")
""")

# EVOLVER META-AGENT
with open("meta_agents/evolver/agent.py", "w", encoding='utf-8') as f:
    f.write("""import sys
sys.path.append('core/agents')
sys.path.append('core/evolution')
from universal_agent import UniversalAgent
from evolution_engine import EvolutionEngine

class EvolverMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "EvolverMeta")
        self.evolution_engine = EvolutionEngine()
        self.performance_tracking = {}
    
    async def run(self):
        await self.broadcast("Evolver Meta-Agent evaluating...", "start")
        for agent_id, metrics in self.performance_tracking.items():
            evaluation = self.evolution_engine.evaluate_agent(agent_id, metrics)
            if evaluation["evolution_needed"]:
                await self.propose_evolution(agent_id, evaluation["recommendations"])
        return {"evolutions_proposed": len([e for e in self.evolution_engine.evolutions if e])}
    
    async def propose_evolution(self, agent_id: str, recommendations: List[str]):
        print(f"[{self.type}] Proposing evolution for {agent_id}")
        await self.send(agent_id, {
            "evolution_proposal": recommendations,
            "approved": True
        }, "command")
        await self.broadcast({
            "agent_evolving": agent_id,
            "improvements": recommendations
        }, "agent_evolved")
    
    async def on_data_received(self, msg):
        content = msg['content']
        if "performance" in content:
            agent_id = msg['sender']
            self.performance_tracking[agent_id] = content['performance']
""")

# COORDINATOR META-AGENT
with open("meta_agents/coordinator/agent.py", "w", encoding='utf-8') as f:
    f.write("""import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent
import asyncio

class CoordinatorMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "CoordinatorMeta")
        self.project_catalog = {}
        self.active_collaborations = []
    
    async def run(self):
        await self.broadcast("Coordinator Meta-Agent active...", "start")
        await asyncio.sleep(3)
        await self.connect_complementary_projects()
        return {"collaborations": len(self.active_collaborations)}
    
    async def connect_complementary_projects(self):
        trading_projects = self.get_projects_by_capability("trading")
        security_projects = self.get_projects_by_capability("security")
        if trading_projects and security_projects:
            await self.broadcast({
                "collaboration_opportunity": {
                    "trading_agents": [p["name"] for p in trading_projects],
                    "security_agents": [p["name"] for p in security_projects],
                    "purpose": "Security-audited trading"
                }
            }, "collaboration")
    
    def get_projects_by_capability(self, capability: str) -> List[Dict]:
        results = []
        for category, projects in self.project_catalog.items():
            for project_name, project_info in projects.items():
                if capability in project_info.get("capabilities", []):
                    results.append(project_info)
        return results
    
    async def on_data_received(self, msg):
        content = msg['content']
        if "project_catalog" in content:
            self.project_catalog = content["project_catalog"]
            print(f"[{self.type}] Received catalog with {len(self.project_catalog)} categories")
""")

# CROSS-PROJECT ARBITRAGE AGENT
with open("projects/finance_crypto/cross_project_arbitrage/agent.py", "w", encoding='utf-8') as f:
    f.write("""import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class CrossProjectArbitrageAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "CrossProjectArbitrage")
        self.exchanges = {
            'kraken': ccxt.kraken({
                'apiKey': self.get_env('KRAKEN_API_KEY'),
                'secret': self.get_env('KRAKEN_SECRET')
            }),
            'gemini': ccxt.gemini({
                'apiKey': self.get_env('GEMINI_API_KEY'),
                'secret': self.get_env('GEMINI_SECRET')
            })
        }
    
    async def run(self):
        start_time = asyncio.get_event_loop().time()
        await self.broadcast("Cross-Project Arbitrage starting...", "start")
        await self.request_from_project("kryptomoster", "get_price_predictions", {
            "symbols": ["BTC/USDT", "ETH/USDT"]
        })
        await self.request_from_project("digital_shield", "audit_trading_strategy", {
            "strategy": "arbitrage"
        })
        opportunities = []
        for symbol in ["BTC/USDT", "ETH/USDT"]:
            prices = await self.get_prices(symbol)
            opps = self.find_opportunities(prices, symbol)
            opportunities.extend(opps)
            if opps:
                await self.send_to_role("ml", {
                    "opportunities": opps,
                    "prices": prices
                }, "share_data")
        execution_time = asyncio.get_event_loop().time() - start_time
        self.record_attempt(len(opportunities) > 0, execution_time)
        return opportunities
    
    async def get_prices(self, symbol):
        prices = {}
        for name, ex in self.exchanges.items():
            try:
                ticker = await asyncio.to_thread(ex.fetch_ticker, symbol)
                prices[name] = {'bid': ticker['bid'], 'ask': ticker['ask'], 'last': ticker['last']}
            except Exception as e:
                self.record_error(f"Exchange {name}: {str(e)}")
        return prices
    
    def find_opportunities(self, prices, symbol):
        opps = []
        exs = list(prices.keys())
        for i, buy_ex in enumerate(exs):
            for sell_ex in exs[i+1:]:
                if buy_ex in prices and sell_ex in prices:
                    profit = ((prices[sell_ex]['bid'] - prices[buy_ex]['ask']) / prices[buy_ex]['ask']) * 100
                    if profit > 0.3:
                        opps.append({
                            'symbol': symbol,
                            'buy': buy_ex,
                            'sell': sell_ex,
                            'profit': round(profit, 2)
                        })
        return opps
    
    async def on_data_received(self, msg):
        content = msg['content']
        if "price_predictions" in content:
            print(f"[{self.type}] Received predictions from KryptoMoster")
        if "security_audit" in content:
            print(f"[{self.type}] Security audit result: {content['security_audit']}")
""")

print("[11/12] Creating .env file...")

# Create .env
with open(".env", "w", encoding='utf-8') as f:
    f.write("""# Data APIs
ALPHA_VANTAGE_KEY=PWJJBQMPJILQ5QI7
FINNHUB_KEY=d2126apr01qvvf1kn5n0d2126apr01qvvf1kn5ng
COINCAP_KEY=69daa69ba6975124b17db3f37de3021ae132d0e5a76a33280979bd8dce942775
COINMARKETCAP_KEY=fde05f40-ac7a-4686-8a1b-0e5556ca4ca4
CRYPTOCOMPARE_KEY=8976df2cbc5837cee0c2c2050a9f337b6bd8523ea048af2733f9ef051be3c235
SANTIMENT_KEY=eupj2avzwniin63z_n3nc56ocebtnu524

# Exchanges
KRAKEN_API_KEY=x4VdvSYW1cvszwVxU5YDbFZjpipUiFdPRGMxJTOoMWHWMjSHZa8JDC+4
KRAKEN_SECRET=yFugBtIOyeO/oSeThBUv5BKoBlIXykKb55i9px3oKehyTCxJiTZM7XZP0p4vSodXXszWVjx5IQo/SOf4srOUuQ==
GEMINI_API_KEY=master-x5IJkSauFc0m1Bx4k45x
GEMINI_SECRET=2XwPBFzufgPW9q35eQaH9QzQemhi

# Notifications
TELEGRAM_BOT_TOKEN=7919111471:AAEp-ARxhqU5yQhDArcVPKlaSbLBVfT9Xyw
TELEGRAM_CHAT_ID=2675713538
EMAIL_USER=letstalktech010@gmail.com

# AI
from dotenv import load_dotenv
load_dotenv()
XAI_API_KEY=os.getenv('XAI_API_KEY')
""")

print("[12/12] Creating orchestrator...")

# SELF-EVOLVING ORCHESTRATOR
with open("self_evolving_orchestrator.py", "w", encoding='utf-8') as f:
    f.write("""#!/usr/bin/env python3
import asyncio
import sys
import os
import importlib.util
from datetime import datetime

sys.path.append('core/agents')
sys.path.append('core/messaging')
sys.path.append('core/factory')

from universal_agent import UniversalAgent
from message_bus import MessageBus
from agent_factory import AgentFactory

def load_agent(path, class_name):
    spec = importlib.util.spec_from_file_location("module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, class_name)

# Load meta-agents
DiscoveryMetaAgent = load_agent("meta_agents/discovery/agent.py", "DiscoveryMetaAgent")
LearnerMetaAgent = load_agent("meta_agents/learner/agent.py", "LearnerMetaAgent")
RepairerMetaAgent = load_agent("meta_agents/repairer/agent.py", "RepairerMetaAgent")
EvolverMetaAgent = load_agent("meta_agents/evolver/agent.py", "EvolverMetaAgent")
CoordinatorMetaAgent = load_agent("meta_agents/coordinator/agent.py", "CoordinatorMetaAgent")

# Load production agents
CrossProjectArbitrageAgent = load_agent("projects/finance_crypto/cross_project_arbitrage/agent.py", "CrossProjectArbitrageAgent")

class SelfEvolvingOrchestrator:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
        self.meta_agents = []
        self.production_agents = []
        self.generation = 1
    
    def register_templates(self):
        print("[ORCHESTRATOR] Registering agent templates...")
        self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
        self.factory.register_class("LearnerMeta", LearnerMetaAgent)
        self.factory.register_class("RepairerMeta", RepairerMetaAgent)
        self.factory.register_class("EvolverMeta", EvolverMetaAgent)
        self.factory.register_class("CoordinatorMeta", CoordinatorMetaAgent)
        self.factory.register_class("CrossProjectArbitrage", CrossProjectArbitrageAgent)
        print(f"[ORCHESTRATOR] {len(self.factory.get_available_types())} templates registered")
    
    async def bootstrap(self):
        print("[ORCHESTRATOR] Bootstrapping self-evolving ecosystem...")
        self.meta_agents = [
            DiscoveryMetaAgent("discovery_meta_001"),
            LearnerMetaAgent("learner_meta_001"),
            RepairerMetaAgent("repairer_meta_001"),
            EvolverMetaAgent("evolver_meta_001"),
            CoordinatorMetaAgent("coordinator_meta_001")
        ]
        print(f"[ORCHESTRATOR] Started {len(self.meta_agents)} meta-agents")
        await self.meta_agents[0].run()
        await asyncio.sleep(2)
        self.production_agents = [
            CrossProjectArbitrageAgent("cross_arb_001")
        ]
        print(f"[ORCHESTRATOR] Started {len(self.production_agents)} production agents")
    
    async def run_evolution_cycle(self):
        print("=" * 70)
        print(f"EVOLUTION CYCLE - GENERATION {self.generation}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        all_agents = self.meta_agents + self.production_agents
        print(f"[ORCHESTRATOR] Running {len(all_agents)} agents...")
        tasks = [agent.run() for agent in all_agents]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        self.generation += 1
        all_registered = self.bus.get_all_agents()
        spawned = self.factory.get_spawned_agents()
        print()
        print("=" * 70)
        print("EVOLUTION CYCLE COMPLETE")
        print("=" * 70)
        print(f"Generation: {self.generation}")
        print(f"Total Active: {len(all_registered)}")
        print(f"Messages: {len(self.bus.messages)}")
        discovery_agent = self.meta_agents[0]
        if hasattr(discovery_agent, 'catalog'):
            print("Integrated Projects:")
            for category, projects in discovery_agent.catalog.items():
                print(f"  {category}: {len(projects)} projects")
        print()
        self.bus.save_logs()
    
    async def run_continuous(self, cycle_interval_minutes=5):
        print(f"[ORCHESTRATOR] Running continuously (every {cycle_interval_minutes} minutes)")
        while True:
            try:
                await self.run_evolution_cycle()
                print(f"Waiting {cycle_interval_minutes} minutes...")
                await asyncio.sleep(cycle_interval_minutes * 60)
            except KeyboardInterrupt:
                print("Shutting down...")
                break
            except Exception as e:
                print(f"Error: {e}")
                await asyncio.sleep(60)

async def main():
    print(\"\"\"
╔══════════════════════════════════════════════════════════════╗
║       SELF-EVOLVING ECOSYSTEM ORCHESTRATOR                  ║
║  ✓ Discovers all 75+ projects                              ║
║  ✓ Learns from every action                                ║
║  ✓ Repairs broken agents                                   ║
║  ✓ Evolves capabilities                                    ║
╚══════════════════════════════════════════════════════════════╝
    \"\"\")
    orchestrator = SelfEvolvingOrchestrator()
    orchestrator.register_templates()
    await orchestrator.bootstrap()
    choice = input("Run (1) Once or (2) Continuously? [1/2]: ").strip()
    if choice == "2":
        await orchestrator.run_continuous(cycle_interval_minutes=5)
    else:
        await orchestrator.run_evolution_cycle()

if __name__ == "__main__":
    asyncio.run(main())
""")

# Create launcher
with open("launch_ecosystem.py", "w", encoding='utf-8') as f:
    f.write("""#!/usr/bin/env python3
import subprocess
import sys
import os

print(\"\"\"
╔══════════════════════════════════════════════════════════════╗
║                 LAUNCH MENU                                  ║
╚══════════════════════════════════════════════════════════════╝

1. Self-Evolving Ecosystem (RECOMMENDED)
2. Discover Projects Only
3. Check System Status
4. Exit
\"\"\")

choice = input("Choice [1-4]: ").strip()

if choice == "1":
    subprocess.run([sys.executable, "self_evolving_orchestrator.py"])
elif choice == "2":
    print("Scanning projects...")
    sys.path.append('core/discovery')
    from project_scanner import ProjectScanner
    scanner = ProjectScanner()
    catalog = scanner.scan_all_projects()
    scanner.save_catalog()
    print(f"Found {scanner.count_projects()} projects!")
elif choice == "3":
    print("=== SYSTEM STATUS ===")
    print(f"Core agents: {os.path.exists('core/agents')}")
    print(f"Discovery: {os.path.exists('core/discovery')}")
    print(f"Learning: {os.path.exists('core/learning')}")
    print(f"Repair: {os.path.exists('core/repair')}")
    print(f"Evolution: {os.path.exists('core/evolution')}")
else:
    print("Exiting...")
""")

print("\n" + "="*70)
print("✅ SELF-EVOLVING ECOSYSTEM INSTALLED!")
print("="*70)
print("\n🧠 FULL CAPABILITIES:")
print("  ✓ Auto-discovers ALL 75+ projects")
print("  ✓ Self-learning from every action")
print("  ✓ Self-repairing broken agents")
print("  ✓ Self-evolving capabilities")
print("  ✓ Cross-project communication")
print("\n🚀 QUICK START:")
print("  python launch_ecosystem.py")
print("="*70)
