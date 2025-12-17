# Agentic-pharmaceutical-AI

This is an agentic AI system for pharmaceutical innovation, focusing on drug repurposing. It consists of a web-based chatbot interface and multiple worker agents that analyze market, patent, clinical, and other aspects to provide insights and generate reports.

## Modules

- **User Interface**: Web-based chatbot using Streamlit.
- **Master Agent**: Orchestrates the worker agents.
- **Worker Agents**:
  - IQVIA Insights: Market analysis.
  - EXIM Trends: Trade analysis.
  - Patent Landscape: IP assessment.
  - Clinical Trials: Trial data.
  - Internal Knowledge: Organizational insights.
  - Web Intelligence: External signals.
- **Insight Synthesis**: Consolidates findings.
- **Report Generator**: Creates PDF reports.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `streamlit run app.py`

## Usage

Enter a query like "Analyze repurposing of Aspirin for new indications" in the chat interface.