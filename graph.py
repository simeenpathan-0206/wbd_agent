from langgraph.graph import StateGraph, END
from state import EmailState
from agents import (
    email_parsing_agent,
    intent_classifier_agent,
    ci_agent,
    discrepancy_agent,
    dr_agent
)
 
def build_graph():
    graph = StateGraph(EmailState)
 
    graph.add_node("parse", email_parsing_agent)
    graph.add_node("classify", intent_classifier_agent)
    graph.add_node("ci", ci_agent)
    graph.add_node("discrepancy", discrepancy_agent)
    graph.add_node("dr", dr_agent)
 
    graph.set_entry_point("parse")
    graph.add_edge("parse", "classify")
 
    graph.add_conditional_edges(
        "classify",
        lambda s: s.intent,
        {"CI": "ci", "DR": "dr"}
    )
 
    graph.add_edge("ci", "discrepancy")
    graph.add_edge("discrepancy", END)
    graph.add_edge("dr", END)
 
    return graph.compile()