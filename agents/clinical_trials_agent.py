from utils.agent_base import BaseAgent
import pandas as pd

class ClinicalTrialsAgent(BaseAgent):
    def __init__(self):
        super().__init__("Clinical Trials")

    def process(self, query):
        # Mock trial data
        data = {
            "Trial ID": ["NCT001", "NCT002"],
            "Phase": ["Phase 2", "Phase 3"],
            "Indication": ["Cancer", "Diabetes"],
            "Sponsor": ["PharmaCorp", "BioTech"]
        }
        return {
            "summary": "Clinical trials: 2 ongoing trials in relevant indications.",
            "tables": pd.DataFrame(data)
        }