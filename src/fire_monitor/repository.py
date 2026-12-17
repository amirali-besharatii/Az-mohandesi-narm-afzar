"""Simple JSON-lines repository for synthetic event records."""
import json
from pathlib import Path
from .models import AnalysisResult

class JsonlEventRepository:
    def __init__(self, path: str = "data/events.jsonl") -> None:
        self.path = Path(path)

    def save(self, result: AnalysisResult) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        record = {"source_id": result.source_id, "status": result.status.value, "summary": result.summary}
        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, ensure_ascii=False) + "\\n")
