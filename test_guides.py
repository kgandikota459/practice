import csv
import unittest
from datetime import date
from io import StringIO

from dashboard import check_in, roster
from exports import schedule_csv
from models import Booking, BookingState, Tour
from store import TourStore


class GuideTests(unittest.TestCase):
    def setUp(self):
        self.store = TourStore(
            [Tour(1, 7, "Old Port", date(2026, 6, 4)),
             Tour(2, 8, "Museum Mile", date(2026, 6, 3))],
            [Booking(11, 1, "Sam", 2, 1),
             Booking(12, 1, "Anya", 1),
             Booking(13, 1, "Kai", 1, state=BookingState.WAITLISTED),
             Booking(14, 1, "Mina", 2, state=BookingState.CANCELLED),
             Booking(15, 2, "Jo", 3)],
        )

    def test_schedule_download(self):
        rows = csv.reader(StringIO(schedule_csv(self.store, 7)))
        self.assertEqual(list(rows), [["Date", "Tour"], ["2026-06-04", "Old Port"]])

    def test_roster(self):
        groups = roster(self.store, 7, 1)
        self.assertEqual([b.guest for b in groups], ["Anya", "Sam"])
        self.assertEqual(sum(b.party_size for b in groups), 4)

    def test_other_guide(self):
        with self.assertRaises(LookupError):
            roster(self.store, 8, 1)

    def test_check_in(self):
        check_in(self.store, 7, 1, 12)
        groups = roster(self.store, 7, 1)
        self.assertEqual(groups[0].state, BookingState.CHECKED_IN)
        self.assertEqual(len(groups), 2)

    def test_cannot_check_in_waitlisted_group(self):
        with self.assertRaises(LookupError):
            check_in(self.store, 7, 1, 13)
