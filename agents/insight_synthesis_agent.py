from utils.agent_base import BaseAgent

class InsightSynthesisAgent(BaseAgent):
    def __init__(self):
        super().__init__("Insight Synthesis")

    def process(self, agent_outputs):
        # Synthesize all outputs
        summaries = [output.get('summary', '') for output in agent_outputs.values()]
        synthesis = " ".join(summaries)
        recommendations = "Based on analysis, recommend pursuing repurposing with caution on patents."
        return {
            "synthesis": synthesis,
            "recommendations": recommendations
        }