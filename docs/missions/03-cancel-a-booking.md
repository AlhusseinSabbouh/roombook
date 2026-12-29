# Mission 03: cancel a booking

While you worked on module 02, a colleague added more to RoomBook: a page "My bookings", where people can
rename a booking, and a page "Report". The colleague is on holiday. Nobody can explain the code.

## Part 1: a map

Find out, and prove every answer with a file and a line:

1. How does the app know who I am?
2. Which tables exist, and how are they connected?
3. What happens from the click on "Rename" to the changed row?
4. Who may rename a booking, and until when?
5. How does the report count the minutes of a room?

There is an old document, `docs/architecture.md`. Is it still true?

## Part 2: the feature

> "My meeting is off, but the room stays blocked for everybody."
> Omar

- On "My bookings", a person can cancel a booking.
- Only their own booking. For somebody else's booking the answer is 404, so nobody learns that it exists.
- Only before it has started, and only once. Otherwise: 409.
- A cancelled booking is kept, not deleted. "My bookings" still shows it, marked as cancelled.
- The board does not show it any more.
- The report counts it in a new column `cancelled`. It is no meeting, and its minutes do not count.

## Agreed with the team

- Address: `POST /api/bookings/<id>/cancel/`, without any fields. It worked: 200 and the booking.
- Every booking in an answer gets the field `cancelled`, true or false.
- Every room in both reports gets the field `cancelled`, a number.
