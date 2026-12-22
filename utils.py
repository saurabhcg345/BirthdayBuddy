
from datetime import date
import calendar

def get_next_birthday(dob, today=None):
    """
    Returns the next birthday date.
    Handles February 29 birthdays in non-leap years.
    """
    if isinstance(dob, str):
        dob = date.fromisoformat(dob)

    if today is None:
        today = date.today()

    year = today.year

    while True:
        try:
            next_birthday = dob.replace(year=year)
        except ValueError:
            # February 29 in a non-leap year
            next_birthday = date(year, 2, 28)

        if next_birthday >= today:
            return next_birthday

        year += 1

def get_birthday_details(dob, today=None):
    if isinstance(dob, str):
        dob = date.fromisoformat(dob)

    if today is None:
        today = date.today()

    next_birthday = get_next_birthday(dob, today)

    age = next_birthday.year - dob.year
    days_left = (next_birthday - today).days

    return {
        "next_birthday": next_birthday,
        "age": age,
        "days_left": days_left,
        "is_today": days_left == 0
    }

def get_upcoming_birthdays(birthdays, days=30, today=None):
    if today is None:
        today = date.today()

    upcoming = []

    for person in birthdays:
        details = get_birthday_details(person["dob"], today)

        if details["days_left"] <= days:
            upcoming.append({
                "id": person["id"],
                "name": person["name"],
                "dob": person["dob"],
                "relationship": person["relationship"],
                "next_birthday": details["next_birthday"],
                "age": details["age"],
                "days_left": details["days_left"]
            })

    return sorted(upcoming, key=lambda x: x["days_left"])