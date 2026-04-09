from utils.llm import call_llm
from prompts.templates import skill_gap_prompt

def run_skill_gap(resume, jd):
    return call_llm(skill_gap_prompt(resume, jd))