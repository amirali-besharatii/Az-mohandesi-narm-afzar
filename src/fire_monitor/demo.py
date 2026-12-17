"""Run a local demonstration with fabricated values; no device connections."""
import logging
from .analyzer import MessageAnalyzer
from .models import SimulatedMessage
from .repository import JsonlEventRepository

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    analyzer = MessageAnalyzer()
    repository = JsonlEventRepository()
    sample = SimulatedMessage("SIM-001", 82.0, "2026-12-17T10:00:00Z")
    result = analyzer.analyze(sample)
    repository.save(result)
    logging.info("Simulation result for %s: %s", result.source_id, result.status.value)

if __name__ == "__main__":
    main()
