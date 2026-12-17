"""Domain models for synthetic sensor messages."""
from dataclasses import dataclass
from enum import Enum

class EventStatus(str, Enum):
    NORMAL = "normal"
    WARNING = "warning"
    INVALID = "invalid"

@dataclass(frozen=True)
class SimulatedMessage:
    source_id: str
    value: float
    timestamp: str

@dataclass(frozen=True)
class AnalysisResult:
    source_id: str
    status: EventStatus
    summary: str
