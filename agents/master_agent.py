from utils.agent_base import BaseAgent
from agents.iqvia_insights_agent import IQVIAInsightsAgent
from agents.exim_trends_agent import EXIMTrendsAgent
from agents.patent_landscape_agent import PatentLandscapeAgent
from agents.clinical_trials_agent import ClinicalTrialsAgent
from agents.internal_knowledge_agent import InternalKnowledgeAgent
from agents.web_intelligence_agent import WebIntelligenceAgent
from agents.insight_synthesis_agent import InsightSynthesisAgent
from agents.report_generator_agent import ReportGeneratorAgent

class MasterAgent(BaseAgent):
    def __init__(self):
        super().__init__("Master")
        self.workers = [
            IQVIAInsightsAgent(),
            EXIMTrendsAgent(),
            PatentLandscapeAgent(),
            ClinicalTrialsAgent(),
            InternalKnowledgeAgent(),
            WebIntelligenceAgent()
        ]
        self.synthesis_agent = InsightSynthesisAgent()
        self.report_agent = ReportGeneratorAgent()

    def process(self, query):
        # Call all workers
        outputs = {}
        for worker in self.workers:
            outputs[worker.name] = worker.process(query)

        # Synthesize
        synthesis = self.synthesis_agent.process(outputs)

        # Generate report
        report = self.report_agent.process(synthesis)

        return {
            "summary": synthesis['synthesis'],
            "recommendations": synthesis['recommendations'],
            "report": report
        }