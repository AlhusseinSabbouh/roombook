# Architecture of RoomBook

*Written when the project started.*

- `backend/` is a Django REST API, `frontend/` is a Vue app.
- The rules of every app are in its `services.py`.
- A booking stores the name of the person as text. It has no link to an account.
- Everybody who is signed in may rename every booking, at any time.
- The report is calculated every night and stored in its own table.
