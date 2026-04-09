import sys
import os

# Add the root directory to sys.path to allow importing from other directories (like orchestrator and utils)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from orchestrator.graph import build_graph
from utils.parser import parse_pdf

st.title("AI Resume Optimizer")

file = st.file_uploader("Upload Resume")
jd = st.text_area("Paste JD")

if st.button("Run"):
    with open("temp.pdf", "wb") as f:
        f.write(file.read())

    resume = parse_pdf("temp.pdf")
    graph = build_graph()

    result = graph.invoke({
        "resume": resume,
        "jd": jd
    })

    st.write(result)