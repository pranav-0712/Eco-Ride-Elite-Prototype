"""Core carpool logic for EcoRide, kept separate from the UI so it can be tested."""

import re
from dataclasses import dataclass

MAX_SEATS = 8
TIME_PATTERN = re.compile(r"^(0?[1-9]|1[0-2]):[0-5][0-9]\s?(AM|PM)$", re.IGNORECASE)

STATUS_ACTIVE = "Active"
STATUS_ON_HOLD = "On-Hold"
STATUS_FULL = "Full"


class RideError(ValueError):
    """Raised when a ride cannot be created or updated. The message is shown to the user."""

    def __init__(self, title: str, message: str):
        super().__init__(message)
        self.title = title
        self.message = message


@dataclass
class Ride:
    driver: str
    plate: str
    origin: str
    destination: str
    time: str
    seats: int
    status: str = STATUS_ACTIVE

    def as_row(self) -> tuple:
        return (self.driver, self.plate, self.origin, self.destination,
                self.time, self.seats, self.status)


def normalize_time(value: str) -> str:
    """Return the time as 'HH:MM AM/PM', or raise RideError if it is not valid."""
    value = value.strip()
    match = TIME_PATTERN.match(value)
    if not match:
        raise RideError("Format Error", "Departure time must look like 09:00 AM.")
    clock, period = value[:-2].strip(), match.group(2).upper()
    hours, minutes = clock.split(":")
    return f"{int(hours):02d}:{minutes} {period}"


class RideManager:
    def __init__(self):
        self.rides: list[Ride] = []

    def add_ride(self, driver, plate, origin, destination, time, seats) -> Ride:
        driver, plate = driver.strip(), plate.strip().upper()
        origin, destination = origin.strip(), destination.strip()
        seats, time = str(seats).strip(), time.strip()

        if not all([driver, plate, origin, destination, time, seats]):
            raise RideError("Missing Info", "All fields are required!")
        if origin.lower() == destination.lower():
            raise RideError("Route Error", "Origin and Destination cannot be the same place.")
        if not seats.isdigit() or not 1 <= int(seats) <= MAX_SEATS:
            raise RideError("Format Error", f"Seats must be a whole number from 1 to {MAX_SEATS}.")

        ride = Ride(driver, plate, origin, destination, normalize_time(time), int(seats))
        self.rides.append(ride)
        return ride

    def _get(self, index: int) -> Ride:
        if not 0 <= index < len(self.rides):
            raise RideError("No Ride Selected", "Please select a ride from the table first.")
        return self.rides[index]

    def book_seat(self, index: int) -> Ride:
        ride = self._get(index)
        if ride.status != STATUS_ACTIVE or ride.seats <= 0:
            raise RideError("Unavailable", "This ride is full or currently on hold.")
        ride.seats -= 1
        if ride.seats == 0:
            ride.status = STATUS_FULL
        return ride

    def toggle_status(self, index: int) -> Ride:
        ride = self._get(index)
        if ride.status == STATUS_FULL:
            raise RideError("Ride Full", "A full ride cannot be put on hold or reopened.")
        ride.status = STATUS_ON_HOLD if ride.status == STATUS_ACTIVE else STATUS_ACTIVE
        return ride

    def remove_ride(self, index: int) -> Ride:
        ride = self._get(index)
        del self.rides[index]
        return ride
