import unittest

from parking import ENTRY_FEE, HOURLY_FEE, ParkingLot, calculate_duration, parse_time


class ParkingTimeTests(unittest.TestCase):
    def test_parse_valid_time(self):
        self.assertEqual(parse_time("09:30"), 570)

    def test_reject_invalid_time(self):
        with self.assertRaises(ValueError):
            parse_time("25:10")

    def test_overnight_duration(self):
        self.assertEqual(calculate_duration("23:30", "01:00"), 90)


class ParkingLotTests(unittest.TestCase):
    def setUp(self):
        self.lot = ParkingLot()

    def test_ticket_ids_increase(self):
        first = self.lot.register_entry("Pride", "08:00")
        second = self.lot.register_entry("Samand", "08:10")
        self.assertEqual((first.ticket_id, second.ticket_id), (1, 2))

    def test_entry_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            self.lot.register_entry("  ", "08:00")

    def test_one_hour_fee(self):
        self.lot.register_entry("Pride", "12:00")
        result = self.lot.register_exit("Pride", "12:00", "13:00")
        self.assertEqual(result["amount"], ENTRY_FEE + HOURLY_FEE)
        self.assertEqual(result["discount"], 0)

    def test_incomplete_hour_is_not_charged(self):
        self.lot.register_entry("Pride", "12:00")
        result = self.lot.register_exit("Pride", "12:00", "13:59")
        self.assertEqual(result["full_hours"], 1)
        self.assertEqual(result["amount"], ENTRY_FEE + HOURLY_FEE)

    def test_discount_starts_at_eight_hours(self):
        self.lot.register_entry("Samand", "08:00")
        result = self.lot.register_exit("Samand", "08:00", "16:00")
        self.assertEqual(result["subtotal"], 170_000)
        self.assertEqual(result["discount"], 34_000)
        self.assertEqual(result["amount"], 136_000)

    def test_exit_closes_only_matching_active_record(self):
        self.lot.register_entry("Pride", "08:00")
        self.lot.register_entry("Samand", "08:30")
        self.lot.register_exit("Pride", "08:00", "09:00")
        self.assertEqual([r.vehicle_name for r in self.lot.active_records], ["Samand"])

    def test_unknown_vehicle_cannot_exit(self):
        with self.assertRaises(ValueError):
            self.lot.register_exit("Unknown", "08:00", "09:00")

    def test_overnight_exit(self):
        self.lot.register_entry("Dena", "23:00")
        result = self.lot.register_exit("Dena", "23:00", "01:00")
        self.assertEqual(result["duration_minutes"], 120)
        self.assertEqual(result["amount"], ENTRY_FEE + 2 * HOURLY_FEE)


if __name__ == "__main__":
    unittest.main()
