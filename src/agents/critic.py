from typing import TypedDict


class ResearchState(TypedDict):
    topic: str
    research: str
    critique: str
    gaps: str


def critic_node(state: ResearchState):
    print("\n[Critic Node Running]")

    research = state["research"]

    critique_output = f"""
    Critique:
    - Research is too generic
    - Missing real-world examples
    - No mention of risks or limitations
    """

    return {
        "critique": critique_output
    }