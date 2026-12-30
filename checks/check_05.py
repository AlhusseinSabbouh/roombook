"""Module 05: did the agent write tests that really protect the booking rules?"""

import ast

from versions import ROOT, tests_pass

SERVICES = "apps/bookings/services.py"
TESTS = ROOT / "backend/apps/bookings/tests"


def test_files(word):
    """The test files of the bookings that contain this word."""
    found = [path for path in TESTS.glob("test_*.py") if word in path.read_text(encoding="utf-8")]
    return [path.relative_to(ROOT / "backend").as_posix() for path in found]


def rules():
    """The code of book_room without one rule, once for every rule."""
    source = (ROOT / "backend" / SERVICES).read_text(encoding="utf-8")

    def refusals(tree):
        for function in ast.walk(tree):
            if isinstance(function, ast.FunctionDef) and function.name == "book_room":
                for node in ast.walk(function):
                    if isinstance(node, ast.If) and any(isinstance(n, ast.Raise) for n in node.body):
                        yield node

    for number in range(len(list(refusals(ast.parse(source))))):
        tree = ast.parse(source)
        rule = list(refusals(tree))[number]
        condition = ast.unparse(rule.test)
        rule.test = ast.Constant(False)
        yield condition, ast.unparse(tree)


def unit():
    """There are unit tests that call book_room"""
    assert test_files("book_room("), "no test in apps/bookings/tests calls book_room"


def integration():
    """There are integration tests that book through the API"""
    assert test_files("/api/bookings/"), "no test in apps/bookings/tests uses /api/bookings/"


def green():
    """All your tests are green"""
    assert tests_pass(SERVICES), "a test is red: python lab.py test"


def noticed():
    """Your unit tests notice when a rule of book_room is switched off"""
    files = test_files("book_room(")
    assert files, "there are no unit tests yet"
    versions = list(rules())
    assert versions, "book_room has no rule that this check can switch off"
    missed = [name for name, code in versions if tests_pass(SERVICES, code=code, only=files) is not False]
    assert not missed, f"no unit test fails without the rule: {'; '.join(missed)}"


CHECKS = [unit, integration, green, noticed]
