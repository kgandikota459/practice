from dataclasses import dataclass
from datetime import date
from enum import Enum


class BookingState(Enum):
    WAITLISTED = "waitlisted"
    CONFIRMED = "confirmed"
    CHECKED_IN = "checked_in"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class Tour:
    id: int
    guide_id: int
    title: str
    day: date


@dataclass(frozen=True)
class Booking:
    id: int
    tour_id: int
    guest: str
    adults: int
    children: int = 0
    state: BookingState = BookingState.CONFIRMED

    @property
    def party_size(self) -> int:
        return self.adults + self.children
