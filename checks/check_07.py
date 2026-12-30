"""Module 07: are the parts of the harness there, and does the hook block the right edits?

The check cannot see whether your rules are good. Only your next mission shows that.
"""

import json
import re
import subprocess
import sys

from versions import ROOT

HOOK = ROOT / ".claude/hooks/protect_files.py"


def text(path):
    where = path.relative_to(ROOT).as_posix()
    assert path.exists(), f"there is no {where}"
    return path.read_text(encoding="utf-8-sig")


def head(path):
    """The lines between the two --- at the top of a file."""
    found = re.match(r"---\s*\n(.*?)\n---", text(path), re.DOTALL)
    assert found, f"{path.relative_to(ROOT).as_posix()} needs a head between two lines with ---"
    return found.group(1)


def rules():
    """Rules: AGENTS.md is short, and names the test command and the place of the rules"""
    content = text(ROOT / "AGENTS.md")
    lines = [line for line in content.splitlines() if line.strip()]
    assert 5 <= len(lines) <= 40, f"5 to 40 lines, please. Yours has {len(lines)}"
    for word in ("lab.py test", "services.py"):
        assert word in content, f"it does not mention {word}"


def claude():
    """Rules: Claude Code finds them through CLAUDE.md"""
    assert "@AGENTS.md" in text(ROOT / "CLAUDE.md"), "CLAUDE.md needs the line @AGENTS.md"


def agents():
    """Agents: all five are there, and explorer, planner and reviewer can only read"""
    for name in ("explorer", "planner", "implementer", "tester", "reviewer"):
        top = head(ROOT / f".claude/agents/{name}.md")
        assert f"name: {name}" in top, f"the name in {name}.md has to be {name}"
        assert "description:" in top, f"{name}.md has no description: when is this agent used?"
        if name in ("implementer", "tester"):
            continue
        tools = re.search(r"(?m)^tools:.*(?:\n\s+-.*)*", top)
        assert tools, f"{name}.md has no line with tools, so the {name} may use all of them"
        for word in ("Edit", "Write", "Bash"):
            assert word not in tools.group(), f"the {name} may use {word}, so it can change files"


def skill():
    """Skill: it has a name and says when to use it"""
    top = head(ROOT / ".claude/skills/mission/SKILL.md")
    assert "name: mission" in top, "the name has to be mission"
    assert "description:" in top, "the description is missing: when is it used?"


def answer(path):
    """What the hook says to Claude when it wants to edit this file: the exit code and the reason."""
    event = {"hook_event_name": "PreToolUse", "tool_name": "Edit", "tool_input": {"file_path": path}}
    result = subprocess.run(
        [sys.executable, HOOK], input=json.dumps(event), cwd=ROOT, capture_output=True, text=True
    )
    return result.returncode, result.stderr.strip()


def hook():
    """Hook: it blocks requirements.txt and package.json, and allows other files"""
    text(HOOK)
    for path in ("backend/requirements.txt", str(ROOT / "frontend" / "package.json")):
        code, reason = answer(path)
        assert code == 2, f"exit code 2 blocks an edit. For {path} the script answers {code}"
        assert reason, "Claude needs a reason: print it to sys.stderr"
    code, reason = answer(str(ROOT / "backend/apps/bookings/services.py"))
    assert code == 0, f"services.py should be allowed, but the script answers {code}: {reason[-200:]}"


def switched_on():
    """Hook: settings.json starts it before every edit"""
    settings = json.loads(text(ROOT / ".claude/settings.json"))
    for entry in settings.get("hooks", {}).get("PreToolUse", []):
        commands = json.dumps(entry.get("hooks", []))
        if HOOK.name in commands:
            matcher = entry.get("matcher", "")
            assert "Edit" in matcher and "Write" in matcher, 'the matcher should be "Edit|Write"'
            return
    raise AssertionError(f"PreToolUse in .claude/settings.json does not start {HOOK.name}")


CHECKS = [rules, claude, agents, skill, hook, switched_on]
