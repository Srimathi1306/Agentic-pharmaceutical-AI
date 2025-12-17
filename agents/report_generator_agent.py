from utils.agent_base import BaseAgent
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

class ReportGeneratorAgent(BaseAgent):
    def __init__(self):
        super().__init__("Report Generator")

    def process(self, synthesis):
        # Generate PDF report
        filename = "reports/report.pdf"
        c = canvas.Canvas(filename, pagesize=letter)
        c.drawString(100, 750, "Pharmaceutical Innovation Report")
        c.drawString(100, 730, synthesis.get('synthesis', ''))
        c.drawString(100, 710, synthesis.get('recommendations', ''))
        c.save()
        return {"report_path": filename}