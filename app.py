import streamlit as st
from agents.master_agent import MasterAgent

st.title("Pharmaceutical Innovation AI Chatbot")

# Initialize agent
if 'agent' not in st.session_state:
    st.session_state.agent = MasterAgent()

# Chat interface
if prompt := st.chat_input("Enter your research query"):
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = st.session_state.agent.process(prompt)
        st.write(response['summary'])
        st.write("Recommendations:", response['recommendations'])
        if 'report' in response and 'report_path' in response['report']:
            st.download_button("Download Report", data=open(response['report']['report_path'], 'rb'), file_name="report.pdf")