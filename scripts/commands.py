"""The commands of lab.py."""

import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser

from scripts.common import (
    BACKEND,
    DATABASE,
    FRONTEND,
    LOG,
    PYTHON,
    ROOT,
    VENV,
    VITE,
    WINDOWS,
    Cancelled,
    Stop,
    ask,
    command_name,
    confirm,
    git,
    git_knows,
    manage,
    python_is_new_enough,
    require_setup,
    run_logged,
)

NETWORK_HELP = (
    "Check your internet connection, then run setup again.\n"
    "On a company network, try a phone hotspot: a proxy or VPN may be blocking downloads."
)

API_PORT, WEB_PORT = 8000, 5173

# ---------- setup ----------


def check_tools():
    if not python_is_new_enough():
        raise Stop(
            f"Python 3.11 or newer is needed. This is {sys.version.split()[0]}.",
            "Install it from https://www.python.org/downloads/ , open a new terminal,\n"
            "and run setup again.",
        )
    if not shutil.which("git"):
        raise Stop(
            "Git was not found.",
            "Install it from https://git-scm.com/downloads , open a new terminal,\n"
            "and run setup again.",
        )
    node = shutil.which("node")
    version = subprocess.run([node, "-v"], capture_output=True, text=True).stdout if node else ""
    major, minor = map(int, (re.findall(r"\d+", version) + ["0", "0"])[:2])
    if not ((major == 22 and minor >= 12) or major == 24 or major >= 26) or not shutil.which("npm"):
        raise Stop(
            f"Node.js 24 is needed. {'This is ' + version.strip() if version else 'Not found'}.",
            "Install the LTS version from https://nodejs.org/ , open a new terminal,\n"
            "and run setup again.",
        )


def create_environment():
    if PYTHON.exists():
        works = subprocess.run([PYTHON, "-m", "pip", "--version"], capture_output=True)
        if works.returncode == 0:
            return
    shutil.rmtree(VENV, ignore_errors=True)
    fix = "Delete the folder backend/.venv and run setup again."
    if sys.platform.startswith("linux"):
        fix = "On Ubuntu or Debian run:  sudo apt install python3-venv\nThen run setup again."
    run_logged([sys.executable, "-m", "venv", VENV], fix)


def install_backend():
    pip = [PYTHON, "-m", "pip", "install", "--disable-pip-version-check"]
    run_logged([*pip, "-r", "requirements.txt"], NETWORK_HELP)


def install_frontend():
    npm = shutil.which("npm")
    run_logged([npm, "ci", "--no-audit", "--no-fund"], NETWORK_HELP, FRONTEND)


def prepare_database():
    manage("migrate", "--no-input")
    manage("seed")


def run_tests_quietly():
    run_logged([PYTHON, "-m", "pytest", "-q"], "Send the file setup.log to the host.")


def build_quietly():
    run_logged(build_command(), "Send the file setup.log to the host.", FRONTEND)


def build_command():
    return [shutil.which("node"), VITE, "build", "--logLevel", "warn"]


def setup(options):
    confirm(
        options,
        "SET UP ROOMBOOK",
        "Downloads the packages for Django and Vue, only into this folder.",
        "Creates a database with invented rooms and meetings, if there is none.",
        "Runs all tests. It takes one to three minutes.",
    )
    LOG.write_text(f"Python {sys.version}\nSystem {sys.platform}\n", encoding="utf-8")
    steps = [
        ("Checking Python, Git and Node.js", check_tools),
        ("Creating the Python environment", create_environment),
        ("Installing the packages of the backend", install_backend),
        ("Installing the packages of the frontend", install_frontend),
        ("Creating the database", prepare_database),
        ("Testing the backend", run_tests_quietly),
        ("Building the frontend", build_quietly),
    ]
    for number, (title, step) in enumerate(steps, 1):
        print(f"[{number}/{len(steps)}] {title} ... ", end="", flush=True)
        try:
            step()
        except Stop:
            print("FAILED")
            raise
        print("OK")
    print("\n" + "=" * 52)
    print("  PASS  -  RoomBook is ready.")
    print(f"  Start it with:  {command_name('run')}")
    print("=" * 52)


# ---------- run ----------


def port_is_free(port):
    with socket.socket() as probe:
        probe.settimeout(0.3)
        return probe.connect_ex(("127.0.0.1", port)) != 0


def answers(url, seconds=30):
    """Wait until the app answers. "Sign in first" (401) is a good answer too."""
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return True
        except urllib.error.HTTPError as answer:
            if answer.code == 401:
                return True
            time.sleep(0.3)  # For a moment, the frontend is ready before the backend.
        except OSError:
            time.sleep(0.3)
    return False


def start_server(command, cwd, **environment):
    """Start a server in its own group, so that it can be stopped with all its children."""
    group = (
        {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
        if WINDOWS
        else {"start_new_session": True}
    )
    environment = {**os.environ, "PYTHONUNBUFFERED": "1", **environment}
    return subprocess.Popen(command, cwd=cwd, env=environment, stdin=subprocess.DEVNULL, **group)


def stop_server(process):
    if WINDOWS:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True)
    else:
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    process.wait(timeout=10)


def run(options, fresh=False):
    require_setup()
    for port in (API_PORT, WEB_PORT):
        if not port_is_free(port):
            raise Stop(
                f"Something is running on port {port} already. Perhaps RoomBook itself?",
                "Look for an open RoomBook window and press Ctrl+C there. Then try again.",
            )
    url = f"http://localhost:{WEB_PORT}/"
    confirm(
        options,
        "RESET THE DATA AND START ROOMBOOK" if fresh else "START ROOMBOOK",
        *(["Deletes the database and restores the sample data. Your code stays."] if fresh else []),
        "Starts the backend (Django) and the frontend (Vue).",
        f"Opens {url} in your browser.",
        "Ctrl+C in this window stops both.",
    )
    if fresh:
        fresh_database()
        print("The sample data is restored.\n", flush=True)
    else:
        prepare_database()  # A new migration from you or from your agent is applied here.
    backend = [PYTHON, "manage.py", "runserver", f"127.0.0.1:{API_PORT}"]
    servers = [
        start_server(backend, BACKEND),
        start_server([shutil.which("node"), VITE], FRONTEND, WEB_PORT=str(WEB_PORT)),
    ]
    try:
        works = answers(url) and answers(f"{url}api/accounts/me/")
        if options.smoke:
            print("PASS: the app answers." if works else "FAIL: the app does not answer.")
            return 0 if works else 1
        if not works:
            raise Stop("RoomBook does not answer.", "Read the lines above, then try again.")
        webbrowser.open(url)
        print(f"\n  RoomBook is running: {url}\n  Press Ctrl+C here to stop it.\n", flush=True)
        while all(server.poll() is None for server in servers):
            time.sleep(0.5)
        raise Stop("One of the two servers has stopped.", "Read the lines above, then try again.")
    except KeyboardInterrupt:
        print("\nRoomBook has stopped.")
        return 0
    finally:
        for server in servers:
            stop_server(server)


def reset_run(options):
    return run(options, fresh=True)


# ---------- test and check ----------


def test(options):
    require_setup()
    confirm(
        options,
        "RUN ALL TESTS",
        "Tests the backend, and builds the frontend once to find mistakes.",
        "Your code and your data stay as they are.",
    )
    coverage = ["--cov=apps", "--cov-report=term-missing:skip-covered"] if options.coverage else []
    backend = subprocess.run([PYTHON, "-m", "pytest", "-q", *coverage], cwd=BACKEND).returncode
    frontend = subprocess.run(build_command(), cwd=FRONTEND).returncode
    print(f"\nBackend:  {'FAIL: a test is red.' if backend else 'PASS'}")
    print(f"Frontend: {'FAIL: it does not build.' if frontend else 'PASS'}")
    return backend or frontend


def current_module():
    """start-04 and my-module-04 are module 4. main is module 2: module 1 has no mission."""
    try:
        branch = git("branch", "--show-current")
    except Stop:
        return None
    if branch == "main":
        return 2
    found = re.fullmatch(r"(?:start|my-module)-0(\d)(?:-\d+)?", branch)
    return int(found[1]) if found else None


def check(options):
    require_setup()
    module = options.module or current_module()
    if not module:
        answer = ask("\nWhich module? 2 to 8: ")
        module = int(answer) if answer.isdecimal() else 0
    if not (ROOT / "checks" / f"check_{module:02d}.py").exists():
        raise Stop(f"There is no check for module {module}.", "Use a number from 2 to 8.")
    confirm(
        options,
        f"CHECK OF MODULE {module}",
        "Tries the app against the rules of the mission.",
        "It uses its own test data. Your code and your data stay as they are.",
    )
    return subprocess.run([PYTHON, ROOT / "checks" / "run.py", str(module)], cwd=BACKEND).returncode


# ---------- reset ----------


def fresh_database():
    try:
        DATABASE.unlink(missing_ok=True)
    except PermissionError:
        raise Stop(
            "The database is in use.", "Stop RoomBook first: press Ctrl+C in its window."
        ) from None
    prepare_database()


def reset(options):
    require_setup()
    code = options.code
    if not code and not options.yes:
        print("\nRESET\n\n  1  Only the sample data. My code stays.")
        print("  2  The sample data, and throw away my code changes since the last commit.")
        answer = ask("\n1 or 2 (Enter = cancel): ")
        if answer not in ("1", "2"):
            raise Cancelled
        code = answer == "2"
    if code:
        changes = git("status", "--porcelain")
        if changes:
            print(f"\nThese changes will be lost:\n\n{changes}")
            # An agent must not decide this, so it asks also with --yes.
            if ask("\nThis cannot be undone. Type  discard  to continue: ") != "discard":
                raise Cancelled
            git("reset", "--hard")
            git("clean", "-fd")
        print("\nYour code is back at the last commit.")
    fresh_database()
    print("The sample data is restored.")


# ---------- next module ----------


def free_name(name):
    """my-module-03, or my-module-03-2 if that exists already."""
    number, found = 1, name
    while git_knows(f"refs/heads/{found}"):
        number += 1
        found = f"{name}-{number}"
    return found


def has_own_commits(branch):
    """Commits that are on no branch of the host, so switching could lose sight of them."""
    return bool(branch) and git("rev-list", "--count", branch, "--not", "--remotes=origin") != "0"


def save_work(module):
    """Put everything on a branch of the student, and leave main and start-NN clean."""
    branch = git("branch", "--show-current")
    changes = git("status", "--porcelain")
    if not changes and not has_own_commits(branch):
        return
    if not branch.startswith("my-module-"):
        mine = free_name(f"my-module-0{module}")
        print(f"> git switch -c {mine}")
        git("switch", "-c", mine)
        branch = mine
    if changes:
        print('> git add -A\n> git commit -m "My work"')
        git("add", "-A")
        git("commit", "-m", f"My work in module {module}")
    print(f"  Your work is saved on the branch {branch}.")


def package_files():
    paths = (BACKEND / "requirements.txt", FRONTEND / "package-lock.json")
    return [path.read_bytes() for path in paths]


def install_what_changed(before):
    """Usually nothing, so the next module needs no downloads from pip and npm."""
    now = package_files()
    if now[0] != before[0]:
        install_backend()
    if now[1] != before[1]:
        install_frontend()


def next_module(options):
    require_setup()
    module = options.module
    if not module:
        answer = ask("\nWhich module do you want to start? 3 to 8, or 9 for the finished app: ")
        module = int(answer) if answer.isdecimal() else 0
    if module not in range(3, 10):
        raise Stop("There is no such module.", "Use a number from 3 to 8, or 9 for the end.")
    target = f"start-0{module}" if module < 9 else "finished"
    if not (port_is_free(API_PORT) and port_is_free(WEB_PORT)):
        raise Stop("RoomBook is still running.", "Press Ctrl+C in its window, then try again.")
    confirm(
        options,
        f"GO TO {target.upper()}",
        "Saves your work with Git on your own branch. Nothing is lost.",
        f"Downloads {target}. It contains the solution of the module before.",
        "Restores the sample data.",
    )
    print(f"> git fetch origin {target}")
    try:
        git("fetch", "origin", f"+refs/heads/{target}:refs/remotes/origin/{target}")
    except Stop as problem:
        raise Stop(
            f"{target} is not online yet, or you have no internet.\n{problem}",
            "Your work is untouched. Wait until the host has published it, then try again.",
        ) from None
    save_work(current_module() or module - 1)
    before = package_files()
    print(f"> git switch {target}")
    git("switch", "--no-track", "-C", target, f"origin/{target}")
    install_what_changed(before)
    fresh_database()
    print("\n" + "=" * 52)
    print(f"  READY  -  You are on {target}.")
    print("  Start a new conversation in your agent.")
    print(f"  Start the app with:  {command_name('run')}")
    print("=" * 52)
