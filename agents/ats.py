from utils.llm import call_llm
from prompts.templates import ats_prompt

def run_ats(resume, jd):
    return call_llm(ats_prompt(resume, jd))