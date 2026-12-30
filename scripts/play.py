"""A game: you are the model, and this program is the tools.

You cannot open files here. You can only ask. The program does what you ask, and nothing more.
"""

import re

from scripts.common import ask, confirm

LIMIT = 12
TASK = "Which room can Sara's team use on Friday for the workshop?"
REQUESTS = """  search WORD     which files contain this word?   (WORD* also shows what stands in them)
  read FILE       what stands in this file?        (FOLDER* reads all files of a folder)
  answer TEXT     I know it. The game ends"""

# A small invented building. The answer is spread over several files.
WORLD = {
    "people/sara": "Sara works in the team Design.",
    "people/omar": "Omar works in the team Sales.",
    "teams/design": "Design has 7 people. Two guests join them for every workshop.",
    "teams/sales": "Sales has 5 people.",
    "meetings/workshop": "A workshop needs a screen, and a seat for everybody.",
    "meetings/interview": "An interview needs 3 seats and a door that closes.",
    "rooms/focus-room": "Focus Room: 4 seats, no screen.",
    "rooms/meeting-room": "Meeting Room: 8 seats, screen.",
    "rooms/project-room": "Project Room: 10 seats, screen.",
    "rooms/seminar-room": "Seminar Room: 12 seats, screen.",
    "rooms/training-room": "Training Room: 20 seats, no screen.",
    "calendar/thursday": "Project Room is taken all day.",
    "calendar/friday": "Seminar Room is taken all day. All other rooms are free.",
}


def letters(text):
    """Compare only letters and digits, so that upper case and hyphens do not matter."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


def details(names):
    return "\n".join(f"{name}: {WORLD[name]}" for name in names)


def search(word):
    """Only the names of the files. With a star at the end, also what stands in them."""
    hits = [name for name, text in WORLD.items() if letters(word) in letters(name + text)]
    return (details(hits) if word.endswith("*") else "\n".join(hits)) or "Nothing found."


def read(name):
    """One file. With a star at the end, all files that start like this: rooms* or rooms/*."""
    if name.endswith("*"):
        hits = [key for key in WORLD if letters(key).startswith(letters(name))]
        return details(hits) or f"There is no file {name}."
    hits = [key for key in WORLD if letters(key).endswith(letters(name))]
    return WORLD[hits[0]] if len(hits) == 1 else f"There is no file {name}."


TOOLS = {"search": search, "read": read}


def next_request():
    """Ask until it is one of the three requests. A wrong line costs nothing."""
    while True:
        verb, _, rest = ask("\n  You: ").partition(" ")
        if verb in (*TOOLS, "answer") and letters(rest):
            return verb, rest.strip()
        print("\n  I am only the tools. I do not think. I can do this:\n")
        print(REQUESTS)


def show(title, text):
    print(f"\n  {title}")
    for line in text.splitlines():
        print(f"    {line}")


def play(options):
    confirm(
        options,
        "A GAME: YOU ARE THE MODEL",
        "You ask, and this program opens the files for you.",
        "It reads only its own small invented building. Nothing changes.",
    )
    show("YOUR TASK", TASK)
    print("\n  You cannot open a file. You can only write one of these requests:\n")
    print(REQUESTS)
    start = size = len(TASK)
    used, answer = 0, None
    while used < LIMIT:
        verb, rest = next_request()
        if verb == "answer":
            answer = rest
            break
        used += 1
        result = TOOLS[verb](rest)  # The program acts, not the model.
        show(f"RESULT of request {used} of {LIMIT}", result)
        size += len(f"{verb} {rest}{result}")
        print(f"\n  You have now read {size} characters. What do you know? What is missing?")
    if answer is None:
        print(f"\n  Stopped: {LIMIT} requests are used up. Every loop needs a limit.")
        answer = ask("\n  Your best answer: ") or "none"
    print("\n" + "=" * 52)
    print(f"  Your answer:   {answer}")
    print(f"  Requests:      {used}")
    print(f"  Your context:  from {start} to {size} characters")
    print("  Who opened the files: you, or the program?")
    print("=" * 52)
    print("\n  The solution comes on the big screen.")
