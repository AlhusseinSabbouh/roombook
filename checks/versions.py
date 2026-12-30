"""Do the tests of the student notice a wrong version of the code?

The wrong version replaces one file in a copy of the backend, and the student's own tests run against it.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def tests_pass(target, code=None, only=()):
    """True: all green. False: a test is red. None: the tests cannot run with this file.

    code: replaces the file target in the copy. only: run just these test files.
    """
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "backend"
        ignore = shutil.ignore_patterns(".venv", "__pycache__", "db.sqlite3", ".pytest_cache")
        shutil.copytree(ROOT / "backend", copy, ignore=ignore)
        if code is not None:
            (copy / target).write_text(code, encoding="utf-8")
        command = [sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", *only]
        code = subprocess.run(command, cwd=copy, capture_output=True).returncode
    return {0: True, 1: False}.get(code)
