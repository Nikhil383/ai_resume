from utils.llm import call_llm
from prompts.templates import bullet_prompt

def run_bullet(resume, jd):
    return call_llm(bullet_prompt(resume, jd))