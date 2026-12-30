# Mission 06: review, then clean

An agent has written `backend/apps/reports/services.py`. It has two functions, one for the day and one for the
week. It works, but it is hard to read and hard to change:

- **Copied code:** one function is a copy of the other, so every change has to be made twice.
- **Names that say nothing:** `x`, `n`, `m`, `c` and `a`.
- **Many `for` and `if` inside each other:** you have to keep too much in your head.

## Your work, in this order

1. **Review.** In a new conversation, ask the agent what is wrong with the file. It changes nothing.
2. **Refactor.** Clear names, one calculation for both reports, fewer `for` and `if` inside each other.
   The answers of both reports stay the same.
3. **Fix.** The week report fails when all bookings of a room are cancelled. Fix it as a separate step.
4. **Check.** Run the check, and read the diff yourself.

Two differences between the reports are wanted, so keep them:

- The day report rounds the average. The week report rounds it down.
- The day report shows every room. The week report leaves out rooms without bookings.
