# RoomBook

See the meeting rooms of a building, and who uses them today. It is the project of the workshop
"AI-Assisted Programming with AI Agents". It is a small, normal project, and you build the rest of it
during the day. All people and meetings are invented.

- `backend/`: Django REST Framework. One app for each topic, in `backend/apps/`.
- `frontend/`: Vue 3 with Vite. The code is in `frontend/src/`.

## Set up and run

You need [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) 3.11 or newer,
and [Node.js](https://nodejs.org/) 24 LTS (22.12 or newer and 26 work too).

| | Windows | macOS and Linux |
|---|---|---|
| Set up, once | `.\scripts\setup.bat` | `bash scripts/setup.sh` |
| Start the app | `.\scripts\run.bat` | `bash scripts/run.sh` |

You can also double-click the `.bat` files. Every command says what it will do and asks first.
The app opens at http://localhost:5173.

## Sign in

The people are `sara`, `omar` and `lina`. Everybody has the password `demo12345`.
The Django admin is at http://localhost:8000/admin/, for `admin` with the same password.

## During the workshop

On macOS and Linux write `bash scripts/check-mission.sh` instead of `.\scripts\check-mission.bat`.

| Command | What it does |
|---|---|
| `.\scripts\check-mission.bat` | Is the mission of my module done? |
| `.\scripts\test.bat` | Runs all tests. Add `--coverage` to see lines without a test |
| `.\scripts\reset.bat` | Restores the sample data, or throws your code changes away |
| `.\scripts\reset-run.bat` | Restores the sample data, then starts the app. Your code stays |
| `.\scripts\play.bat` | The game of module 1 |

### Go to the next module

Stop RoomBook with Ctrl+C. Then save your work on your own branch, and switch. From module 2 to module 3:

```
git switch -c my-module-02
git add -A
git commit -m "My work"
git fetch
git switch start-03
```

Then run `.\scripts\reset.bat` and type `1`, so that the sample data fits the new code.
After module 8 the last branch is `finished`.

**Not finished with a module?** That is fine. `start-03` contains the solution of module 2, and you go on
with everybody. Your own work stays on its branch: `git branch` lists them, for example `my-module-02`.

## Your laptop does not let you install anything?

On GitHub choose **Code > Codespaces > Create codespace on main**. In the terminal there, run
`bash scripts/setup.sh`, and then `bash scripts/run.sh`.
