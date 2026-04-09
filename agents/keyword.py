from utils.llm import call_llm
from prompts.templates import keyword_prompt

def run_keyword(resume, jd):
    return call_llm(keyword_prompt(resume, jd))