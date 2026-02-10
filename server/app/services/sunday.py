from datetime import date
from calendar import Calendar


def list_sundays_in_month(month: int, year: int) -> list[date]:
    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")
    if year < 1:
        raise ValueError("year must be greater than 0")

    cal = Calendar(firstweekday=0)
    return [
        day
        for day in cal.itermonthdates(year, month)
        if day.month == month and day.weekday() == 6
    ]
