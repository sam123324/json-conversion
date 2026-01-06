from langgraph.graph import StateGraph
from app.models.state import WorkflowState
from app.services.llm import extract
from app.services.validation import validate
from app.services.normalizer import normalize

def build_graph():
    g = StateGraph(WorkflowState)

    def llm_node(state):
        state["llm_output"] = extract(state["merged_text"])
        return state


    def validate_node(state):
        try:
            claim = normalize(state["llm_output"])
            state["validated_claim"] = claim.model_dump()
        except Exception as e:
            state["errors"].append(str(e))
        return state


    g.add_node("llm", llm_node)
    g.add_node("validate", validate_node)

    g.add_edge("llm", "validate")
    g.set_entry_point("llm")
    g.set_finish_point("validate")

    return g.compile()
