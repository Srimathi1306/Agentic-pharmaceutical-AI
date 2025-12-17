from utils.agent_base import BaseAgent

class InternalKnowledgeAgent(BaseAgent):
    def __init__(self):
        super().__init__("Internal Knowledge")

    def process(self, query):
        # Mock internal data
        return {
            "summary": "Internal insights: Past efforts in similar molecules show promise in repurposing.",
            "takeaways": ["Aligns with strategy", "Avoid duplication"]
        }