import pytest

from ride_manager import (RideError, RideManager, STATUS_ACTIVE, STATUS_FULL,
                          STATUS_ON_HOLD, normalize_time)


def make(manager, **overrides):
    data = dict(driver="Jay Bhosale", plate="mh 12 ab 1234", origin="Kothrud",
                destination="Baner", time="9:05 am", seats="2")
    data.update(overrides)
    return manager.add_ride(**data)


def test_add_ride_normalizes_input():
    ride = make(RideManager())
    assert ride.plate == "MH 12 AB 1234"
    assert ride.time == "09:05 AM"
    assert ride.seats == 2
    assert ride.status == STATUS_ACTIVE


@pytest.mark.parametrize("field,value", [
    ("driver", ""), ("plate", "  "), ("origin", ""), ("time", ""), ("seats", ""),
])
def test_missing_fields_rejected(field, value):
    with pytest.raises(RideError, match="required"):
        make(RideManager(), **{field: value})


def test_same_origin_and_destination_rejected():
    with pytest.raises(RideError, match="cannot be the same"):
        make(RideManager(), origin="Baner", destination=" baner ")


@pytest.mark.parametrize("seats", ["0", "9", "-1", "two", "2.5"])
def test_invalid_seats_rejected(seats):
    with pytest.raises(RideError, match="Seats"):
        make(RideManager(), seats=seats)


@pytest.mark.parametrize("value", ["25:00 AM", "9 AM", "09:60 PM", "noon", "13:00 PM"])
def test_invalid_time_rejected(value):
    with pytest.raises(RideError, match="time"):
        normalize_time(value)


def test_booking_last_seat_marks_ride_full():
    m = RideManager()
    make(m, seats="1")
    ride = m.book_seat(0)
    assert ride.seats == 0
    assert ride.status == STATUS_FULL
    with pytest.raises(RideError, match="full or currently on hold"):
        m.book_seat(0)


def test_cannot_book_ride_on_hold():
    m = RideManager()
    make(m)
    assert m.toggle_status(0).status == STATUS_ON_HOLD
    with pytest.raises(RideError):
        m.book_seat(0)
    assert m.toggle_status(0).status == STATUS_ACTIVE


def test_full_ride_cannot_be_toggled():
    m = RideManager()
    make(m, seats="1")
    m.book_seat(0)
    with pytest.raises(RideError, match="full"):
        m.toggle_status(0)


def test_remove_ride_and_bad_index():
    m = RideManager()
    make(m)
    make(m, driver="Varad Panchal")
    assert m.remove_ride(0).driver == "Jay Bhosale"
    assert [r.driver for r in m.rides] == ["Varad Panchal"]
    with pytest.raises(RideError, match="select a ride"):
        m.remove_ride(5)
