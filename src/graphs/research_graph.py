from typing import TypedDict

from langgraph.graph import StateGraph, END

from src.nodes.researcher import researcher_node
from src.nodes.critic import critic_node
from src.nodes.gap_detector import gap_detector_node


class ResearchState(TypedDict):
    topic: str
    research: str
    critique: str
    gaps: str


builder = StateGraph(ResearchState)

# Add nodes
builder.add_node("researcher", researcher_node)
builder.add_node("critic", critic_node)
builder.add_node("gap_detector", gap_detector_node)

# Define flow
builder.set_entry_point("researcher")

builder.add_edge("researcher", "critic")
builder.add_edge("critic", "gap_detector")
builder.add_edge("gap_detector", END)

# Compile graph
graph = builder.compile()