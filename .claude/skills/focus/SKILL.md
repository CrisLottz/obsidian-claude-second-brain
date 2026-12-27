---
name: focus
description: Put every task on pause for a day or a few days so the Telegram morning brief shows only the one or few tasks the user names (a holiday, a day off, one big deadline). Writes the "Focus" section of the to-do list with from/until dates, pushes it so the brief on GitHub sees it, and previews the message. Use when the user runs /focus or says "focus mode tomorrow", "tomorrow I only want to see…", "pause everything else".
argument-hint: "<days> <the task or tasks to keep> | off"
---

# Focus

> **Paths:** every path in this skill is relative to the vault root (its path is in the global `~/.claude/CLAUDE.md`). This skill also works from sessions opened in other folders: there, use full paths and run Git as `git -C <vault> …`.

While the `## Focus` section of `07_personal/todo.md` covers a day, `.github/scripts/morning_brief.py` sends only that section's tasks that morning (done ones struck through) and the Telegram end-of-day reminder sends nothing. The day after `until`, everything comes back on its own, and focus tasks still open show up under *To do now*.

The brief runs on GitHub from the default branch, so **the section only counts once it is pushed**. That is why this skill commits and pushes the to-do list itself: running `/focus` is the user's OK for that push, and only for these two files.

## 1. Read the request

- **Days:** tomorrow by default; also today, a date or a range ("24 to 26 December", "the weekend"). Use the user's time zone (`BRIEF_TIMEZONE`, or the computer's clock). Between midnight and the hour the brief is sent, "tomorrow" is ambiguous: take the next brief's day and say the date explicitly.
- **Tasks:** one or more, in the language the user reads the brief in. If they gave none, ask once which task or tasks to keep, and stop.
- `/focus off` → empty the section (step 2, no dates, no tasks). `/focus` alone → report what the section says now and which days it covers.

## 2. Write the section

Replace the whole `## Focus` section of `07_personal/todo.md` with the Edit tool, keeping its explanation quote (if the note has no such section, add it before `## Next`):

```markdown
## Focus

> While this section covers a day (`from` to `until`, both included), the morning brief shows only these tasks and everything else waits. The day after `until` the normal brief returns on its own, and tasks still open here show up under "To do now". Written by `/focus`.

from: YYYY-MM-DD
until: YYYY-MM-DD

- [ ] The task
```

- One day: `from` and `until` are the same date.
- No `📅` on focus tasks: the dates come from `from` and `until`, and a `📅` would list the task in the normal brief too.
- A task that already lives in another note: write the focus line with a link to its home, `Pay rent ([[todo]])`, and don't move the original (one task, one note). When it is done, close both.
- An old section with open tasks: if its period is over, move those tasks to `## Next` before replacing it and tell the user. If it is still active or upcoming, tell them the new one replaces it.
- Set `updated:` to today, and `author: mixed` if the user wrote the note.

## 3. Log, commit and push

1. Append the session-log line (`00_system/claude_log_YYYY_MM.md`): `- YYYY-MM-DD — Focus from YYYY-MM-DD to YYYY-MM-DD: only "…"; everything else paused — [[todo]]`.
2. `git -C <vault> commit -m "claude: <the log line without its date>" -- 07_personal/todo.md 00_system/claude_log_YYYY_MM.md` (only those two files; run `git add` on the log first if it is new).
3. `git -C <vault> pull --rebase --autostash`; on a conflict run `git rebase --abort`, tell the user and stop. Then `git -C <vault> push`.
4. Check GitHub's copy: `git -C <vault> fetch -q && git -C <vault> show @{u}:07_personal/todo.md` must show the new dates and tasks.

## 4. Show the message

- Run `python .github/scripts/morning_brief.py --dry-run --date <from>` (`PYTHONIOENCODING=utf-8` on Windows) and paste what the bot will send that morning.
- Only when the user asks for a test on Telegram: `gh workflow run morning_brief.yml -f test_date=<from>`, from the vault folder. It runs GitHub's copy, marks the message as a test and archives nothing. Check it with `gh run list -w morning_brief.yml -L 1`.

## 5. Reply

Short, in the user's language: the days, the tasks, the preview from step 4, and the date the normal brief comes back. If the Telegram brief isn't set up, say that the section has no effect until it is (README → "Telegram morning brief").
