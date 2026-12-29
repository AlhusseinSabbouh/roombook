# Mission 07: the harness

Today you gave your agent the same instructions again and again. Now you save them in the project.
The harness is everything around the model: rules, a skill, a reviewer and a hook.

1. **Rules:** `AGENTS.md`, at most 40 lines. Where things are, the test command, how to work, what is not allowed.
   Claude Code finds them through `CLAUDE.md`, which has one line: `@AGENTS.md`
2. **Skill:** `.claude/skills/mission/SKILL.md`, the steps from a mission to a reviewed change.
3. **Reviewer:** `.claude/agents/reviewer.md`, a second agent that can read but not edit.
   `.claude/commands/review.md` starts it when a person types `/review`.
4. **Hook:** `.claude/hooks/protect_files.py`. Claude Code runs it before every edit. It blocks changes to
   `requirements.txt` and `package.json`, because a new package needs a person.
   `.claude/settings.json` says when it runs.

## Test the hook without Claude

The two sample files contain what Claude Code sends to the hook before an edit:

```
cat docs/missions/07-edit-requirements.json | python .claude/hooks/protect_files.py
cat docs/missions/07-edit-services.json | python .claude/hooks/protect_files.py
```

The first one must print why it is blocked. The second one must print nothing, because the edit is allowed.
On macOS and Linux write `python3`.

`.\scripts\check-mission.bat` tells you which parts are still missing.
