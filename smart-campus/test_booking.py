import unittest

from booking import availability_message, can_book


class TestCanBook(unittest.TestCase):
    def setUp(self):
        self.now = 540
        self.blocked = False
        self.existing = [(600, 660)]

    def test_touching_existing_booking(self):
        self.assertTrue(can_book(660, 720, self.now, self.blocked, self.existing))

    def test_overlapping_existing_booking(self):
        self.assertFalse(can_book(630, 690, self.now, self.blocked, self.existing))

    def test_blocked_room(self):
        self.assertFalse(can_book(660, 720, self.now, True, self.existing))

    def test_exactly_two_hours(self):
        self.assertTrue(can_book(720, 840, self.now, self.blocked, self.existing))

    def test_over_two_hours(self):
        self.assertFalse(can_book(720, 841, self.now, self.blocked, self.existing))

    def test_starts_now(self):
        self.assertFalse(can_book(540, 570, self.now, self.blocked, self.existing))

    def test_zero_length_booking(self):
        self.assertFalse(can_book(600, 600, self.now, self.blocked, self.existing))

    def test_reversed_times(self):
        self.assertFalse(can_book(700, 650, self.now, self.blocked, self.existing))

    def test_end_at_1440(self):
        self.assertTrue(can_book(1320, 1440, self.now, self.blocked, []))

    def test_end_after_1440(self):
        self.assertFalse(can_book(1320, 1441, self.now, self.blocked, []))

    def test_empty_existing_bookings(self):
        self.assertTrue(can_book(600, 660, self.now, self.blocked, []))

    def test_multiple_existing_bookings(self):
        existing = [(600, 660), (720, 780), (900, 960)]
        self.assertFalse(can_book(750, 800, self.now, self.blocked, existing))

    def test_existing_bookings_are_not_modified(self):
        existing = [(600, 660), (720, 780)]
        original = existing.copy()
        can_book(800, 850, self.now, self.blocked, existing)
        self.assertEqual(existing, original)

    def test_121_minute_feedback_names_requested_length_and_limit(self):
        message = availability_message(660, 781, self.now, self.blocked, self.existing)
        self.assertEqual(
            message,
            "Unavailable: This request is 121 minutes; the maximum booking length is 120 minutes.",
        )

    def test_121_minute_request_remains_unavailable(self):
        self.assertFalse(can_book(660, 781, self.now, self.blocked, self.existing))

    def test_120_minute_request_remains_available(self):
        self.assertEqual(
            availability_message(660, 780, self.now, self.blocked, self.existing),
            "Available.",
        )

    def test_feedback_does_not_modify_existing_bookings(self):
        original = self.existing.copy()
        availability_message(660, 781, self.now, self.blocked, self.existing)
        self.assertEqual(self.existing, original)


if __name__ == "__main__":
    unittest.main()
