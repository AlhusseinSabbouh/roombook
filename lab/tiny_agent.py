"""A whole agent in one small file. It runs offline and changes nothing.

    python lab/tiny_agent.py            step by step, press Enter for the next step
    python lab/tiny_agent.py --fast     without stopping

The tools are real: they search and read this project. Only the model is played by a script, so that
you can look inside without an account. In a real agent, `ask_model` sends the context to a language
model. Everything else is the same.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = ROOT / "backend"
MAX_ROUNDS = 6
TASK = "When does the building close, and where is that decided?"


# ---------- The tools: ordinary functions. Only they touch the project. ----------


def search(word):
    hits = []
    for path in sorted(CODE.rglob("*.py")):
        if ".venv" in path.parts or "tests" in path.parts or path.name == "conftest.py":
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if word in line:
                hits.append(f"{path.relative_to(CODE).as_posix()}:{number}: {line.strip()}")
    return "\n".join(hits[:8]) or "Nothing found."


def read_file(name):
    path = (CODE / name).resolve()
    if not path.is_relative_to(CODE) or not path.is_file():
        return f"There is no file {name}."
    return path.read_text(encoding="utf-8")


TOOLS = {"search": search, "read_file": read_file}


# ---------- The model: sees only the context, and answers with text. ----------


def ask_model(context):
    """A script that behaves like a model. It has no other information than `context`."""
    results = [entry["text"] for entry in context if entry["from"] == "tool"]
    if not results:
        return {
            "think": "I know nothing about this project. I search first.",
            "tool": "search",
            "input": "closing",
        }
    if results[-1] == "Nothing found.":
        return {
            "think": "That word is not used here. I try another one.",
            "tool": "search",
            "input": "closes",
        }
    found = re.search(r"^([\w/]+)/\w+\.py:\d+:.* (\w+)\.CLOSES", results[-1], re.MULTILINE)
    if found:
        return {
            "think": f"It is called CLOSES and comes from {found[2]}. I read that file.",
            "tool": "read_file",
            "input": f"{found[1]}/{found[2]}.py",
        }
    closes = re.search(r"CLOSES = time\((\d+), (\d+)\)", results[-1])
    if closes:
        clock = f"{int(closes[1]):02d}:{int(closes[2]):02d}"
        return {
            "think": "Now I have the time and the place. I can stop.",
            "answer": f"At {clock}. apps/rooms/services.py decides it, in CLOSES.",
        }
    return {"think": "I found nothing useful.", "answer": "I could not find it."}


# ---------- The loop: observe, think, act, reflect. This makes it an agent. ----------


def show(title, text):
    lines = text.splitlines()
    print(f"\n  {title}")
    for line in lines[:12]:
        print(f"    {line}")
    if len(lines) > 12:
        print(f"    ... and {len(lines) - 12} more lines")


def run_agent(task, wait):
    context = [{"from": "person", "text": task}]
    show("TASK", task)
    for number in range(1, MAX_ROUNDS + 1):
        wait()
        size = sum(len(entry["text"]) for entry in context)
        print(f"\n--- Round {number} ---")
        show("1 OBSERVE", f"The model reads {size} characters of context.")
        decision = ask_model(context)
        show("2 THINK", decision["think"])
        if "answer" in decision:
            show("3 ACT: the model answers", decision["answer"])
            show("4 REFLECT", "The goal is reached. The loop stops.")
            return
        show("3 ACT: the model asks for a tool", f"{decision['tool']}({decision['input']!r})")
        wait()
        result = TOOLS[decision["tool"]](decision["input"])  # The program acts, not the model.
        show("The program does it, and gives back", result)
        show("4 REFLECT", "The result goes into the context. The next round begins with it.")
        context.append({"from": "model", "text": str(decision)})
        context.append({"from": "tool", "text": result})
    print("\nStopped: too many rounds. Every loop needs a limit.")


if __name__ == "__main__":
    print("\n  A TINY AGENT\n")
    print("  It answers one question about this project, step by step.")
    print("  It only searches and reads the files in backend/. Nothing changes.")
    fast = "--fast" in sys.argv or not sys.stdin.isatty()
    run_agent(TASK, wait=(lambda: None) if fast else (lambda: input("\n  [Enter] ")))
