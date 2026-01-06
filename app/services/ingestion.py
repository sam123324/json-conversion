from fastapi import UploadFile
from uuid import uuid4

async def ingest(files: list[UploadFile], raw_text: str | None):
    docs = []

    for f in files or []:
        docs.append({
            "id": str(uuid4()),
            "type": f.content_type,
            "bytes": await f.read()
        })

    if raw_text:
        docs.append({
            "id": str(uuid4()),
            "type": "text",
            "text": raw_text
        })

    return docs
