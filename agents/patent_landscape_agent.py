from utils.agent_base import BaseAgent
import pandas as pd

class PatentLandscapeAgent(BaseAgent):
    def __init__(self):
        super().__init__("Patent Landscape")

    def process(self, query):
        # Mock patent data
        data = {
            "Patent ID": ["US123456", "US789012"],
            "Expiry Date": ["2030-01-01", "2035-05-10"],
            "Status": ["Active", "Active"]
        }
        return {
            "summary": "Patent analysis: 2 active patents, FTO risk low.",
            "tables": pd.DataFrame(data)
        }