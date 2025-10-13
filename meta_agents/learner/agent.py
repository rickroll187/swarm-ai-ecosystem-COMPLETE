import sys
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
