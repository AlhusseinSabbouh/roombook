"""Paths and helpers that all commands share."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"
FRONTEND = ROOT / "frontend"
VENV = BACKEND / ".venv"
DATABASE = BACKEND / "db.sqlite3"
LOG = ROOT / "setup.log"
WINDOWS = os.name == "nt"
PYTHON = VENV / ("Scripts/python.exe" if WINDOWS else "bin/python")
VITE = FRONTEND / "node_modules" / "vite" / "bin" / "vite.js"


class Stop(Exception):
    """Something went wrong. The text says what, and `fix` says what to do."""

    def __init__(self, problem, fix):
        super().__init__(problem)
        self.fix = fix


class Cancelled(Exception):
    """Nobody said yes."""


def command_name(name):
    return rf".\scripts\{name}.bat" if WINDOWS else f"bash scripts/{name}.sh"


def ask(question):
    try:
        return input(question).strip().lower()
    except EOFError:  # An agent or another program started the command.
        raise Cancelled(
            "Nobody answered. Ask the person first, then run it again with --yes."
        ) from None


def confirm(options, title, *lines):
    """Say what will happen, and go on only after a yes."""
    print(f"\n{title}")
    for line in lines:
        print(f"- {line}")
    if not options.yes and ask("\nContinue? (y/n): ") not in ("y", "yes"):
        raise Cancelled
    print(flush=True)


def run_logged(command, fix, cwd=BACKEND):
    """Run quietly. Keep the output in setup.log, and show the end of it if it fails."""
    result = subprocess.run(
        command,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    with LOG.open("a", encoding="utf-8") as log:
        log.write(f"\n$ {' '.join(map(str, command))}\n{result.stdout}")
    if result.returncode != 0:
        tail = "\n".join(result.stdout.strip().splitlines()[-12:])
        raise Stop(f"The last lines were:\n{tail}", fix)


def manage(*arguments):
    run_logged([PYTHON, "manage.py", *arguments], "Read the last line, or raise your hand.")


def require_setup():
    if not PYTHON.exists() or not VITE.exists():
        raise Stop("RoomBook is not set up yet.", f"Run  {command_name('setup')}  first.")


def git(*arguments):
    result = subprocess.run(
        ["git", *arguments],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        raise Stop(
            f"git {arguments[0]}: {(result.stderr or result.stdout).strip()}",
            "Read the message above, or raise your hand.",
        )
    return result.stdout.strip()


def git_knows(name):
    command = ["git", "rev-parse", "--verify", "--quiet", name]
    return subprocess.run(command, cwd=ROOT, capture_output=True).returncode == 0


def python_is_new_enough():
    return sys.version_info >= (3, 11)
