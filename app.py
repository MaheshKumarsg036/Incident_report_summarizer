import streamlit as st
import requests
import json

st.set_page_config(page_title="Incident Report Summarizer", layout="wide")

st.title("⚡ Incident Report Summarizer")
st.markdown("Paste a long incident log or Jira ticket thread to get a crisp executive summary using Chain-of-Thought reasoning.")

# Sidebar for configuration
with st.sidebar:
    st.header("Settings")
    api_url = st.text_input("Backend API URL", value="http://127.0.0.1:8000/summarize")
    st.info("Ensure the FastAPI backend is running before clicking Summarize.")

# Input area
incident_text = st.text_area("Incident Log / Ticket Thread", height=300, placeholder="Paste your logs or Jira thread here...")

if st.button("Analyze & Summarize"):
    if not incident_text.strip():
        st.error("Please paste some incident text first.")
    else:
        with st.spinner("Analyzing incident with Chain-of-Thought..."):
            try:
                response = requests.post(api_url, json={"raw_text": incident_text})
                
                if response.status_code == 200:
                    data = response.json()
                    
                    # Layout for results
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.subheader("Executive Summary")
                        st.write(data["summary"])
                        
                        st.subheader("Root Cause")
                        st.info(data["root_cause"])
                        
                        st.subheader("Impact")
                        st.warning(data["impact"])
                    
                    with col2:
                        st.subheader("Details")
                        st.metric("Severity", data["severity"])
                        
                        st.subheader("Action Items")
                        for action in data["actions"]:
                            st.write(f"- {action}")
                    
                    with st.expander("View Chain-of-Thought Reasoning"):
                        st.write(data["thought_process"])
                        
                else:
                    st.error(f"Error from backend: {response.text}")
            except Exception as e:
                st.error(f"Could not connect to backend: {e}")

st.divider()
st.caption("Built with FastAPI, Streamlit, and Pydantic validation.")
