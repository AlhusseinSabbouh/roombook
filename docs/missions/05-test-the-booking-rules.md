# Mission 05: test the booking rules

The agent has written `book_room`. Now let it write the tests that protect it.

## Your work, in this order

1. **Unit tests.** Ask your agent for tests that call `book_room` directly, one for every rule.
2. **Integration tests.** Ask for tests that use `POST /api/bookings/`, as the app does.
3. **Read the tests.** Find the three parts: **Arrange** (prepare), **Act** (do one thing), **Assert** (check).
4. **Check them.** Run `.\scripts\check-mission.bat`.

The check switches off every rule of `book_room`, one after the other, in a copy of your project.
Your unit tests should notice each one.
