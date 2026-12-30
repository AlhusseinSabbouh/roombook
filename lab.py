"""Everything you need for RoomBook. Uses only built-in Python.

python lab.py            a menu
python lab.py setup      install, create the sample data, run the tests
python lab.py run        start the app and open the browser
python lab.py test       run all tests          (--coverage shows lines without a test)
python lab.py check 2    does the app do what the mission of module 2 asks for?
python lab.py reset      restore the sample data (--code also throws away your code changes)
python lab.py reset-run  restore the sample data, then start the app
python lab.py next 3     save your work, and go to the start of module 3
python lab.py play       a game: you are the model, and the program is the tools

Every command first says what it will do, and asks. An agent cannot answer, so it adds --yes:
python lab.py test --yes
"""

import argparse
import sys

from scripts import commands, play
from scripts.common import Cancelled, Stop, ask

COMMANDS = {
    "setup": (commands.setup, "Set up RoomBook, once"),
    "run": (commands.run, "Start the app"),
    "check": (commands.check, "Is my mission done?"),
    "test": (commands.test, "Run all tests"),
    "reset": (commands.reset, "Restore the sample data, or throw my code changes away"),
    "reset-run": (commands.reset_run, "Restore the sample data, then start the app"),
    "next": (commands.next_module, "Go to the next module"),
    "play": (play.play, "The game of module 1"),
}


def read_options():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("command", nargs="?", choices=COMMANDS)
    parser.add_argument("module", nargs="?", type=int, help="for check and next")
    parser.add_argument("--yes", action="store_true", help="do not ask")
    parser.add_argument("--coverage", action="store_true", help="test: show untested lines")
    parser.add_argument("--code", action="store_true", help="reset: also discard code changes")
    parser.add_argument("--smoke", action="store_true", help="run: start, look once, stop")
    return parser.parse_args()


def choose():
    print("\n  ROOMBOOK\n")
    names = list(COMMANDS)
    for number, name in enumerate(names, 1):
        print(f"   {number}  {COMMANDS[name][1]:<56}{name}")
    answer = ask("\n  Type a number (Enter = quit): ")
    if not answer.isdecimal() or not 1 <= int(answer) <= len(names):
        raise Cancelled
    return names[int(answer) - 1]


def main():
    options = read_options()
    try:
        name = options.command or choose()
        return COMMANDS[name][0](options) or 0
    except Cancelled as reason:
        print(f"\n{reason or 'Nothing was done.'}")
        return 1 if str(reason) else 0
    except KeyboardInterrupt:
        print("\nStopped.")
        return 0
    except Stop as problem:
        print(f"\nFAIL: {problem}\n\nHow to fix it:\n{problem.fix}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
