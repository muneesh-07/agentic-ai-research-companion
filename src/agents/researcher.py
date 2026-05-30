from typing import TypedDict

class ResearchState(TypedDict):
    topic:str
    research:str
    critique:str
    gaps:str
def researcher_node(state: ResearchState):
    print("\n[Researcher Node Running..]")

    topic = state["topic"]

    reserach_output = f""" 
    Research about{topic}
    -AI agents automate workflows
    -Multi-agent systems improve reasoning
    -Memory improves long-term context 
"""
    return {
        "research" : reserach_output
    }