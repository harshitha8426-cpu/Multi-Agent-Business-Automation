def generate_document(payload: dict) -> dict:
    return {"success": True, "mode": "mock", "document_title": payload.get("title", "Workflow report")}
