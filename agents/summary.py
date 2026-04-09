from utils.llm import call_llm
from prompts.templates import summary_prompt

def run_summary(resume, jd):
    return call_llm(summary_prompt(resume, jd))