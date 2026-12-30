# Mission 08: repeat a booking every week

> "Every Tuesday I book the same room at the same time. Ten times in a row."
> Sara

- When people book a room, they can repeat it every week, for 2 to 12 weeks in total.
- Sometimes a week is not possible, because the room is taken. The other weeks are still booked, and
  the person sees which days did not work.
- If no week is possible at all, nothing is booked and the answer is 409.
- Every rule for a single booking is also true for every week.
- The other pages work as before. Each week can be renamed or cancelled alone.

## Agreed with the team

- Address: `POST /api/bookings/repeat/`
- Fields: `room`, `title`, `date`, `start`, `end`, `weeks`. More than 12 or less than 2 weeks: 400.
- It worked: 201 with `booked`, a list of bookings, and `not_possible`, a list with `date` and
  `reason`.

## Deliver

Working code, tests, the Git diff, two sentences in `README.md`, and why you built it like this.
