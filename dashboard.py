from dataclasses import replace

from models import Booking, BookingState
from store import TourStore


def roster(store: TourStore, guide_id: int, tour_id: int) -> list[Booking]:
    bookings = store.bookings_for(guide_id, tour_id)
    active = [
        b for b in bookings
        if b.state in (BookingState.CONFIRMED, BookingState.CHECKED_IN)
    ]
    return sorted(active, key=lambda b: b.guest.casefold())


def check_in(store: TourStore, guide_id: int, tour_id: int, booking_id: int) -> None:
    for booking in roster(store, guide_id, tour_id):
        if booking.id == booking_id:
            store.save(replace(booking, state=BookingState.CHECKED_IN))
            return
    raise LookupError("Booking not on roster")
