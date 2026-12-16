"""
Round 1 Python challenge (variant: crew-checkins, week 2026-W51)

Crews check in from their phones when they arrive at a property, and
each check-in is sent to our server.

Each event looks like this:

    {"checkin_id": "c1", "crew_id": "CREW-1", "property": "12 Oak St", "checked_in_at": "2026-04-06T07:30:00"}

Write current_location(events) that returns a dict of {crew_id: property}
with the property each crew checked in to most recently.

Note: the sender sometimes delivers the same event more than once.

For EVENTS below, the expected result is:

    {"CREW-1": "88 Maple Dr", "CREW-2": "40 Elm Ave"}
"""

EVENTS = [
    {"checkin_id": "c1", "crew_id": "CREW-1", "property": "12 Oak St", "checked_in_at": "2026-04-06T07:30:00"},
    {"checkin_id": "c2", "crew_id": "CREW-2", "property": "40 Elm Ave", "checked_in_at": "2026-04-06T07:45:00"},
    {"checkin_id": "c3", "crew_id": "CREW-1", "property": "7 Pine Rd", "checked_in_at": "2026-04-06T10:15:00"},
    {"checkin_id": "c3", "crew_id": "CREW-1", "property": "7 Pine Rd", "checked_in_at": "2026-04-06T10:15:00"},
    {"checkin_id": "c4", "crew_id": "CREW-1", "property": "88 Maple Dr", "checked_in_at": "2026-04-06T13:00:00"},
]


def current_location(events):
    raise NotImplementedError("Your code goes here")


if __name__ == "__main__":
    print(current_location(EVENTS))
