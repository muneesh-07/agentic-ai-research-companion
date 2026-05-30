from typing import TypedDict


class ResearchState(TypedDict):
    topic: str
    research: str
    critique: str
    gaps: str


def gap_detector_node(state: ResearchState):
    print("\n[Gap Detector Node Running]")

    critique = state["critique"]

    gap_output = f"""
    Missing Areas:
    - Case studies
    - Benchmark comparisons
    - Ethical concerns
    - Scalability analysis
    """

    return {
        "gaps": gap_output
    }