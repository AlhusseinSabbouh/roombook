"""Runs the check of one module:  python lab.py check 2

Every check is a function. Its first line of text says what it looks at. It uses an empty database in
memory, so your data stays as it is.
"""

import importlib
import logging
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "backend"), str(ROOT / "checks")]
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"


def main(module):
    import django
    from django.db import connection, transaction
    from django.test.utils import setup_test_environment

    django.setup()
    logging.disable()  # Refused requests are normal here.
    setup_test_environment()
    connection.creation.create_test_db(verbosity=0)
    checks = importlib.import_module(f"check_{module:02d}").CHECKS
    failed = 0
    for look in checks:
        try:
            with transaction.atomic():
                look()
                transaction.set_rollback(True)
            print(f"  OK       {look.__doc__}")
        except Exception as problem:  # Also a crash of the app is an answer.
            failed += 1
            text = str(problem) or type(problem).__name__
            if not isinstance(problem, AssertionError):
                text = f"{type(problem).__name__}: {text}"
            print(f"  NOT YET  {look.__doc__}\n           {text.splitlines()[0]}")
    done = len(checks) - failed
    print(f"\n{'DONE' if not failed else 'NOT YET'}: {done} of {len(checks)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1])))
