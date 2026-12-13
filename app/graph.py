from functools import lru_cache

from langgraph.graph import END, START, StateGraph

from app import nodes
from app.config import get_settings
from app.state import State


def route_after_evaluation(state: State) -> str:
    s = get_settings()
    good = state["quality_score"] >= s.quality_threshold
    exhausted = state["improvements"] >= s.max_improvements
    return "end" if good or exhausted else "improve"


@lru_cache
def build_workflow():
    g = StateGraph(State)
    g.add_node("basic", nodes.generate_basic_description)
    g.add_node("features", nodes.add_features)
    g.add_node("audience", nodes.identify_audience)
    g.add_node("seo", nodes.generate_seo_keywords)
    g.add_node("marketing", nodes.create_marketing_message)
    g.add_node("final", nodes.polish_final_description)
    g.add_node("evaluate", nodes.evaluate_quality)
    g.add_node("improve", nodes.improve_description)

    g.add_edge(START, "basic")
    for branch in ("features", "audience", "seo"):  # fan out
        g.add_edge("basic", branch)
    g.add_edge(["features", "audience", "seo"], "marketing")  # fan in
    g.add_edge("marketing", "final")
    g.add_edge("final", "evaluate")
    g.add_conditional_edges("evaluate", route_after_evaluation,
                            {"improve": "improve", "end": END})
    g.add_edge("improve", "evaluate")
    return g.compile()
