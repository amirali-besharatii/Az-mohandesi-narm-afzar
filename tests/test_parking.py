import unittest

from parking import (
    ENTRY_FEE,
    HOURLY_FEE,
    ParkingLot,
    calculate_billable_hours,
    calculate_duration,
    parse_datetime,
)


class ParkingDateTimeTests(unittest.TestCase):
    def test_parse_valid_datetime(self):
        self.assertEqual(parse_datetime("2026-12-19 09:30").hour, 9)

    def test_reject_invalid_datetime(self):
        with self.assertRaises(ValueError):
            parse_datetime("2026/12/19 09:30")

    def test_duration_across_midnight_and_date(self):
        self.assertEqual(
            calculate_duration("2026-12-19 23:30", "2026-12-20 01:00"), 90
        )

    def test_exit_must_be_after_entry(self):
        with self.assertRaises(ValueError):
            calculate_duration("2026-12-19 10:00", "2026-12-19 10:00")

    def test_partial_hour_rounds_up(self):
        self.assertEqual(calculate_billable_hours(1), 1)
        self.assertEqual(calculate_billable_hours(60), 1)
        self.assertEqual(calculate_billable_hours(61), 2)
        self.assertEqual(calculate_billable_hours(119), 2)
        self.assertEqual(calculate_billable_hours(120), 2)

    def test_zero_or_negative_duration_is_rejected(self):
        for duration in (0, -1):
            with self.subTest(duration=duration):
                with self.assertRaises(ValueError):
                    calculate_billable_hours(duration)


class ParkingLotTests(unittest.TestCase):
    def setUp(self):
        self.lot = ParkingLot()

    def test_ticket_ids_increase(self):
        first = self.lot.register_entry("12ب345ایران67", "2026-12-19 08:00")
        second = self.lot.register_entry("ایران ۱۲ ۳۴۵ ب ۶۷", "2026-12-19 08:10")
        self.assertEqual((first.ticket_id, second.ticket_id), (1, 2))

    def test_entry_rejects_empty_plate(self):
        with self.assertRaises(ValueError):
            self.lot.register_entry("  ", "2026-12-19 08:00")

    def test_duplicate_active_plate_is_rejected(self):
        self.lot.register_entry("ABC-123", "2026-12-19 08:00")
        with self.assertRaises(ValueError):
            self.lot.register_entry("abc-123", "2026-12-19 09:00")

    def test_one_hour_fee(self):
        self.lot.register_entry("ABC-123", "2026-12-19 12:00")
        result = self.lot.register_exit("ABC-123", "2026-12-19 13:00")
        self.assertEqual(result["billable_hours"], 1)
        self.assertEqual(result["amount"], ENTRY_FEE + HOURLY_FEE)
        self.assertEqual(result["discount"], 0)

    def test_incomplete_hour_is_rounded_up(self):
        self.lot.register_entry("ABC-123", "2026-12-19 12:00")
        result = self.lot.register_exit("ABC-123", "2026-12-19 13:01")
        self.assertEqual(result["billable_hours"], 2)
        self.assertEqual(result["amount"], ENTRY_FEE + 2 * HOURLY_FEE)

    def test_exactly_eight_hours_has_no_discount(self):
        self.lot.register_entry("ABC-123", "2026-12-19 08:00")
        result = self.lot.register_exit("ABC-123", "2026-12-19 16:00")
        self.assertEqual(result["billable_hours"], 8)
        self.assertEqual(result["subtotal"], 100_000)
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["amount"], 100_000)

    def test_more_than_eight_hours_gets_twenty_percent_discount(self):
        self.lot.register_entry("ABC-123", "2026-12-19 08:00")
        result = self.lot.register_exit("ABC-123", "2026-12-19 16:01")
        self.assertEqual(result["billable_hours"], 9)
        self.assertEqual(result["subtotal"], 110_000)
        self.assertEqual(result["discount"], 22_000)
        self.assertEqual(result["amount"], 88_000)

    def test_exit_closes_only_matching_plate(self):
        self.lot.register_entry("ABC-123", "2026-12-19 08:00")
        self.lot.register_entry("XYZ-456", "2026-12-19 08:30")
        self.lot.register_exit("ABC-123", "2026-12-19 09:00")
        self.assertEqual([r.plate_number for r in self.lot.active_records], ["XYZ-456"])

    def test_unknown_plate_cannot_exit(self):
        with self.assertRaises(ValueError):
            self.lot.register_exit("UNKNOWN", "2026-12-19 09:00")

    def test_exit_before_entry_is_rejected_without_closing_record(self):
        self.lot.register_entry("ABC-123", "2026-12-19 12:00")
        with self.assertRaises(ValueError):
            self.lot.register_exit("ABC-123", "2026-12-19 11:00")
        self.assertEqual(len(self.lot.active_records), 1)


if __name__ == "__main__":
    unittest.main()
