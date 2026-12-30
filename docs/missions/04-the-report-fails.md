# Mission 04: the report sometimes fails

> "The day report says: error 500. An hour later it works again. Nobody has changed anything."
> The office manager

Three people have a theory:

- Lina: "It fails when a room has no bookings."
- Omar: "It fails when a day has too many bookings."
- Sara: "It fails in the morning."

`docs/missions/04-access-log.txt` shows what happened yesterday. All requests are for the same day.

## Your work, in this order

1. Read the log. Which theories can you disprove?
2. Make the error happen in the app.
3. Explain the cause: which line, under which condition, and why it works again later.
4. Make the smallest fix.
5. Check it: all tests pass, and the report works in the app.

**Do not change any code before step 4.**

A room where every meeting was cancelled has an average of 0.
