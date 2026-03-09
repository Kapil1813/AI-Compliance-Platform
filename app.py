import streamlit as st
import pandas as pd
import plotly.express as px
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load OpenAI API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Page setup
st.set_page_config(page_title="AI Compliance Platform Simulator", layout="wide")
st.title("AI Compliance Platform Simulator")
st.write("Simulates governance and program management for healthcare compliance platforms.")

# Sidebar metrics
st.sidebar.header("Compliance Program Metrics")
st.sidebar.metric("Active Programs", 4)
st.sidebar.metric("High Risks", 3)
st.sidebar.metric("Upcoming Audits", 1)
st.sidebar.metric("Compliance Controls", 27)

# Compliance Dashboard
st.header("Compliance Program Dashboard")
programs = pd.DataFrame({
    "Program": ["CMS Rule Update", "HIPAA Controls", "Provider Data Compliance"],
    "Health": ["Yellow", "Green", "Red"]
})
st.dataframe(programs)

# RAID Log
st.header("RAID Governance Center")
raid_df = pd.read_csv("sample_raid.csv")
st.dataframe(raid_df)

# Risk visualization
impact_counts = raid_df["Impact"].value_counts()
fig = px.bar(impact_counts, x=impact_counts.index, y=impact_counts.values, title="Compliance Risk Distribution")
st.plotly_chart(fig)

# AI CMS Regulation Analyzer
st.header("AI CMS / HIPAA Regulation Analyzer")
uploaded_file = st.file_uploader("Upload CMS or HIPAA document")

if uploaded_file:
    text = uploaded_file.read().decode("utf-8")
    st.success("Document Uploaded")

    prompt = f"""
You are a healthcare compliance expert.

Analyze this regulation and extract:

1. Compliance Rules
2. Required Controls
3. PHI Risks
4. Program Tasks

Document:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    st.subheader("AI Compliance Analysis")
    st.write(response.choices[0].message.content)

# Audit Readiness Score
st.header("AI Audit Readiness Score")
score = 82
st.metric("Audit Readiness", f"{score}%")
st.write("Key Gaps:")
st.write("- Missing PHI encryption enforcement")
st.write("- Compliance workflow documentation incomplete")
st.write("- Vendor compliance reporting pending")

# Compliance Program Roadmap
st.header("Compliance Program Roadmap")
roadmap = pd.DataFrame({
    "Release": ["Release 1", "Release 2", "Release 3"],
    "Focus": ["CMS Rule Engine", "HIPAA Security Controls", "Compliance Automation"]
})
st.table(roadmap)

# Program Value Impact
st.header("Compliance Program Value Impact")
value_df = pd.DataFrame({
    "Metric": ["Audit Findings Reduced", "Automation", "Operational Efficiency"],
    "Improvement": [40, 35, 30]
})
fig2 = px.bar(value_df, x="Metric", y="Improvement", title="Program Value Impact")
st.plotly_chart(fig2)