#!/usr/bin/env bash
# Finds Python and passes the command on to lab.py.
cd "$(dirname "$0")/.." || exit 1
for candidate in python3 python3.14 python3.13 python3.12 python3.11 python; do
  if "$candidate" -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null; then
    exec "$candidate" lab.py "$@"
  fi
done
echo
echo "FAIL: Python 3.11 or newer was not found."
echo
echo "Install Python from https://www.python.org/downloads/"
echo "On macOS you can also run:  brew install python@3.13"
echo "Then open a new terminal and run setup again."
exit 1
