import unittest
from fire_monitor.analyzer import MessageAnalyzer
from fire_monitor.models import EventStatus, SimulatedMessage

class MessageAnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.analyzer = MessageAnalyzer()

    def test_normal_synthetic_value(self):
        result = self.analyzer.analyze(SimulatedMessage("SIM-1", 20.0, "2026-01-01T00:00:00Z"))
        self.assertEqual(result.status, EventStatus.NORMAL)

    def test_warning_synthetic_value(self):
        result = self.analyzer.analyze(SimulatedMessage("SIM-2", 80.0, "2026-01-01T00:00:00Z"))
        self.assertEqual(result.status, EventStatus.WARNING)

    def test_out_of_range_value_is_invalid(self):
        result = self.analyzer.analyze(SimulatedMessage("SIM-3", 120.0, "2026-01-01T00:00:00Z"))
        self.assertEqual(result.status, EventStatus.INVALID)

    def test_missing_source_is_invalid(self):
        result = self.analyzer.analyze(SimulatedMessage(" ", 20.0, "2026-01-01T00:00:00Z"))
        self.assertEqual(result.status, EventStatus.INVALID)

if __name__ == "__main__":
    unittest.main()
