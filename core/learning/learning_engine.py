import json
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
