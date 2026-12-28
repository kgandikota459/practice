from models import Booking, Tour


class TourStore:
    def __init__(self, tours: list[Tour], bookings: list[Booking]):
        self._tours = {tour.id: tour for tour in tours}
        self._bookings = {b.id: b for b in bookings}

    def schedule(self, guide_id: int) -> list[Tour]:
        tours = [t for t in self._tours.values() if t.guide_id == guide_id]
        return sorted(tours, key=lambda t: t.day)

    def bookings_for(self, guide_id: int, tour_id: int) -> list[Booking]:
        tour = self._tours.get(tour_id)
        if tour is None or tour.guide_id != guide_id:
            raise LookupError("Tour not found")
        return [b for b in self._bookings.values() if b.tour_id == tour_id]

    def save(self, booking: Booking) -> None:
        self._bookings[booking.id] = booking
