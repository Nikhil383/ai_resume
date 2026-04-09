from langgraph.graph import StateGraph, END
from orchestrator.state import ResumeState

from agents.skill_gap import run_skill_gap
from agents.keyword import run_keyword
from agents.bullet import run_bullet
from agents.summary import run_summary
from agents.ats import run_ats
from utils.scorer import score_resume

def skill_gap_node(state: ResumeState):
    state["skill_gap"] = run_skill_gap(state["resume"], state["jd"])
    return state

def keyword_node(state: ResumeState):
    state["keywords"] = run_keyword(state["resume"], state["jd"])
    return state

def bullet_node(state: ResumeState):
    state["bullets"] = run_bullet(state["resume"], state["jd"])
    return state

def summary_node(state: ResumeState):
    state["summary"] = run_summary(state["resume"], state["jd"])
    return state

def ats_node(state: ResumeState):
    state["ats"] = run_ats(state["resume"], state["jd"])
    return state

def scoring_node(state: ResumeState):
    state["score"] = score_resume(state["resume"], state["jd"])
    return state

def should_improve(state: ResumeState):
    if state["score"] < 70:
        return "improve"
    return "end"

def build_graph():
    builder = StateGraph(ResumeState)

    builder.add_node("skill_gap", skill_gap_node)
    builder.add_node("keyword", keyword_node)
    builder.add_node("bullet", bullet_node)
    builder.add_node("summary", summary_node)
    builder.add_node("ats", ats_node)
    builder.add_node("scoring", scoring_node)

    builder.set_entry_point("skill_gap")

    builder.add_edge("skill_gap", "keyword")
    builder.add_edge("keyword", "bullet")
    builder.add_edge("bullet", "summary")
    builder.add_edge("summary", "ats")
    builder.add_edge("ats", "scoring")

    builder.add_conditional_edges(
        "scoring",
        should_improve,
        {
            "improve": "bullet",
            "end": END
        }
    )

    return builder.compile()