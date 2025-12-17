from utils.agent_base import BaseAgent
import pandas as pd

class IQVIAInsightsAgent(BaseAgent):
    def __init__(self):
        super().__init__("IQVIA Insights")

    def process(self, query):
        # Mock data for market analysis
        # In real, would query IQVIA datasets
        molecule = self.extract_molecule(query)
        data = {
            "Market Size (USD)": "5.2B",
            "CAGR (%)": "7.5",
            "Therapy Area": "Oncology",
            "Competitive Intensity": "High"
        }
        return {
            "summary": f"Market analysis for {molecule}: {data}",
            "tables": pd.DataFrame([data])
        }

    def extract_molecule(self, query):
        # Simple extraction, in real use NLP
        words = query.split()
        # Assume first noun or something
        return "Aspirin"  # Mock