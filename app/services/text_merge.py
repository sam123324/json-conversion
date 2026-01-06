def merge_text(docs: list[str]) -> str:
    merged = []
    for i, text in enumerate(docs, start=1):
        merged.append(f"--- PAGE {i} ---\n{text}")
    return "\n\n".join(merged)
