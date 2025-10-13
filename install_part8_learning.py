#!/usr/bin/env python3

print("Installing Part 8: Learning System...")

learning_code = '''import json
import os
from datetime import datetime

class LearningEngine:
    def __init__(self):
        self.history_file = "knowledge_base/learning_history/experience.json"
        self.experiences = []
        self.load_history()
    
    def load_history(self):
        if os.path.exists(self.history_file):
            with open(self.history_file, 'r') as f:
                self.experiences = json.load(f)
            print(f"[LEARNING] Loaded {len(self.experiences)} experiences")
    
    def record_experience(self, agent_type: str, action: str, result: dict, success: bool):
        self.experiences.append({
            "timestamp": datetime.now().isoformat(),
            "agent_type": agent_type,
            "action": action,
            "result": result,
            "success": success
        })
        if len(self.experiences) % 10 == 0:
            self.save_history()
    
    def save_history(self):
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
        with open(self.history_file, 'w') as f:
            json.dump(self.experiences, f, indent=2)
    
    def get_learning_metrics(self):
        if not self.experiences:
            return {}
        total = len(self.experiences)
        successful = sum(1 for e in self.experiences if e["success"])
        return {
            "total_experiences": total,
            "success_rate": successful / total if total > 0 else 0
        }
'''

learner_agent = '''import sys
sys.path.append('core/agents')
sys.path.append('core/learning')
from universal_agent import UniversalAgent
from learning_engine import LearningEngine

class LearnerMetaAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "LearnerMeta")
        self.learning_engine = LearningEngine()
    
    async def run(self):
        await self.broadcast("Learning from experiences...", "start")
        metrics = self.learning_engine.get_learning_metrics()
        await self.broadcast({"learning_metrics": metrics}, "share_data")
        return metrics
    
    async def on_data_received(self, msg):
        content = msg['content']
        if "result" in content and "success" in content:
            self.learning_engine.record_experience(
                agent_type=msg['sender_type'],
                action=content.get('action', 'unknown'),
                result=content.get('result', {}),
                success=content['success']
            )
'''

with open("core/learning/learning_engine.py", "w") as f:
    f.write(learning_code)

with open("meta_agents/learner/agent.py", "w") as f:
    f.write(learner_agent)

print("✓ Part 8 complete!")
print("Next: python install_part9_full_orchestrator.py")