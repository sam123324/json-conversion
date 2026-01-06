from fastapi import APIRouter, UploadFile, Form
from app.workflow.graph import build_graph
from app.services.ingestion import ingest
from app.services.ocr import run_ocr
from app.services.text_merge import merge_text

router = APIRouter()
graph = build_graph()

@router.get("/")
def health():
    return {"Status" : "Started"}

@router.post("/extract")
async def extract_claim(
    files: list[UploadFile] = [],
    raw_text: str = Form(None)
):
    docs = await ingest(files, raw_text)

    texts = [run_ocr(d) for d in docs]
    merged = merge_text(texts)

    state = {
        "merged_text": merged,
        "llm_output": None,
        "validated_claim": None,
        "errors": [],
        "retry_count": 0
    }

    result = graph.invoke(state)

    return {
        "data": result["validated_claim"],
        "errors": result["errors"]
    }
