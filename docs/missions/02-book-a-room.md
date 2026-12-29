# Mission 02: book a room

> "I can see that the Focus Room is free at two. But I still have to walk to the reception to book it."
> Lina, who works here

People want to book a room on the board.

## What the people of the building told us

- A booking has a room, a title, a day, a start and an end.
- It belongs to the person who is signed in. Nobody can book in the name of somebody else.
- Nobody can be in the building before it opens or after it closes.
- A meeting ends after it starts. A meeting cannot start in the past.
- Nobody can work in a room that is under repair.
- When a booking is refused, people want to read why.

## Agreed with the team

- Address: `POST /api/bookings/`
- Fields: `room` (the id), `title`, `date`, `start`, `end`
- It worked: 201, and the answer is the new booking.
- A field is missing or is not a time: 400. A rule of the building says no: 409.

## Not in this mission

Two meetings in the same room at the same time. We solve that in module 05.
