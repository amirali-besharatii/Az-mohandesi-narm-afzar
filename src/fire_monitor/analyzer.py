"""Pure analysis logic for synthetic training data only."""
from .models import AnalysisResult, EventStatus, SimulatedMessage

class MessageAnalyzer:
    def analyze(self, message: SimulatedMessage) -> AnalysisResult:
        if not message.source_id.strip() or not message.timestamp.strip():
            return AnalysisResult(message.source_id, EventStatus.INVALID, "Missing identifier or timestamp")
        if not 0.0 <= message.value <= 100.0:
            return AnalysisResult(message.source_id, EventStatus.INVALID, "Value outside demonstration range")
        # Illustrative software classification; not a real fire threshold.
        status = EventStatus.WARNING if message.value >= 75.0 else EventStatus.NORMAL
        return AnalysisResult(message.source_id, status, "Synthetic training-data classification")
