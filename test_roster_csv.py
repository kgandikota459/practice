import unittest
from datetime import date

from dashboard import check_in
from exports import roster_csv
from models import Booking, BookingState, Tour
from store import TourStore


class RosterDownloadTests(unittest.TestCase):
    def setUp(self):
        self.store = TourStore(
            [Tour(1, 7, "River Walk", date(2026, 6, 5))],
            [Booking(11, 1, "Morgan", 2, 1),
             Booking(12, 1, "Dev", 1),
             Booking(13, 1, "Lee", 2, state=BookingState.CANCELLED)],
        )

    def test_download(self):
        text = roster_csv(self.store, 7, 1)
        self.assertEqual(text.splitlines(), [
            "Guest,Party size,Checked in",
            "Dev,1,No",
            "Morgan,3,No",
        ])

    def test_check_in_is_shown(self):
        check_in(self.store, 7, 1, 11)
        text = roster_csv(self.store, 7, 1)
        self.assertIn("Morgan,3,Yes", text)

    def test_other_guide_cannot_download(self):
        with self.assertRaises(LookupError):
            roster_csv(self.store, 8, 1)
