from utils.agent_base import BaseAgent
import pandas as pd

class EXIMTrendsAgent(BaseAgent):
    def __init__(self):
        super().__init__("EXIM Trends")

    def process(self, query):
        # Mock trade data
        data = {
            "Country": ["China", "India", "USA"],
            "Import Volume (tons)": [1000, 800, 500],
            "Export Volume (tons)": [1200, 900, 400]
        }
        return {
            "summary": "Supply-chain analysis: Sourcing from China and India dominant.",
            "tables": pd.DataFrame(data)
        }