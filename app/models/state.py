from typing import TypedDict, Optional, List

class WorkflowState(TypedDict):
    merged_text: Optional[str]
    llm_output: Optional[dict]
    validated_claim: Optional[dict]
    errors: List[str]
    retry_count: int
