# Mission 07: the harness

Today you gave your agent the same instructions again and again. Now you save them in the project.
The harness is everything around the model: rules, agents, a skill and a hook.

1. **Rules:** `AGENTS.md`, at most 40 lines. Where things are, the test command, how to work, what is not allowed.
   Claude Code finds them through `CLAUDE.md`, which has one line: `@AGENTS.md`
2. **Agents:** a small team in `.claude/agents`. Each agent has one job and its own rule.
   - `explorer.md` finds the facts, each with a file and a line.
   - `planner.md` writes the plan. It never writes code. You approve the plan before anybody builds.
   - `implementer.md` builds what the plan says. It never changes a test.
   - `tester.md` writes and runs the tests. It never changes the app code.
   - `reviewer.md` lists the problems. It changes nothing.

   Explorer, planner and reviewer only read: their tools are Read, Grep and Glob.
3. **Skill:** `.claude/skills/mission/SKILL.md`, the steps from a mission to a reviewed change.
4. **Hook:** `.claude/hooks/protect_files.py`. Claude Code runs it before every edit. It blocks changes to
   `requirements.txt` and `package.json`, because a new package needs a person.
   `.claude/settings.json` says when it runs.

There are two types of hooks. **Before** an edit (`PreToolUse`), a hook can stop it. **After** an edit
(`PostToolUse`), it can only check the result. You build one of the first type.

## Test the hook without Claude

The two sample files contain what Claude Code sends to the hook before an edit:

```
cat docs/missions/07-edit-requirements.json | python .claude/hooks/protect_files.py
cat docs/missions/07-edit-services.json | python .claude/hooks/protect_files.py
```

The first one must print why it is blocked. The second one must print nothing, because the edit is allowed.
On macOS and Linux write `python3`.

`.\scripts\check-mission.bat` tells you which parts are still missing.
