# Changelog

All notable changes to this template. Dates are ISO (YYYY-MM-DD). Versions follow [Semantic Versioning](https://semver.org/): a change that makes existing notes or settings behave differently bumps the minor or major number and is listed under **Upgrading**. Each version is tagged `vX.Y.Z` and published as a [GitHub release](https://github.com/CrisLottz/obsidian-claude-second-brain/releases) with its notes from this file and the marketplace zip.

## [Unreleased]

- The logo and the social preview card have a style of their own: nerve cells under a fluorescence microscope (#29).

## [1.3.0] — 2026-12-27 · Project states and focus mode

### Upgrading from 1.2.0

A vault made from the template does not receive updates by itself. Copy these files into it: `00_system/vault_conventions.md` (or only its §4, §5, §6 and the new §12 if you changed yours), `CLAUDE.md`, `AGENTS.md`, `.obsidian/types.json`, `03_projects/projects.base`, both scripts and both brief workflows in `.github/` (keep your own cron line and time zone), and the `focus`, `day-close`, `weekly-review` and `new-project` skills in `.claude/skills/`. Then re-run `install.py` once to link `/focus`.

- **`done` means less than before.** It is now only for what ended and left no product. Look at your finished projects once: one in real use becomes `done_static` (needs no upkeep) or `done_maintained` (needs looking after). Nothing breaks if you leave them as they are.
- **The brief has new sections.** What was under *Next 7 days* is now split into *Today*, *Tomorrow* and *Next 7 days*, and tasks overdue for more than 14 days are only counted.
- **One brief a day.** The scheduled run now skips the day when a brief already went out, for example after a manual run.

### Added

- Project states `done_static` and `done_maintained`, with a test for each one, the properties `waiting_on` and `review`, and a **Maintained** section in the root note, in the project hubs and in `projects.base` (`vault_conventions` §5 and §6).
- `/weekly-review` checks project states: active with no progress in 30 days, blocked without a reason, paused with its review date reached, finished with open tasks.
- `/focus`: for a day or a few days the brief shows only the tasks you choose, and the Telegram end-of-day reminder stays quiet.
- Previews of the brief: `--date YYYY-MM-DD` on your computer, and a test date in the workflow to receive that day's brief on Telegram marked as a test.
- A guide to send the brief at an exact time with an external cron service, with GitHub's schedule as a backup (README).
- Task rules (§4): only the owner's own actions are tasks, and the AI never adds one nobody asked for.
- Facts about the owner (§12): the AI doesn't present old facts as current; it gives the date of the last mention.

### Changed

- The morning brief lists *Today*, *Tomorrow*, *Next 7 days* and *Overdue* before *To do now* and the next steps; long-overdue tasks collapse into one line.
- `/day-close` and the end-of-day reminder include `done_maintained` projects; `/new-project` puts each project under the hub section of its state.
- The `second-brain-setup` references carry the same rules.

## [1.2.0] — 2026-12-22 · Structure rules

### Upgrading from 1.1.0

A vault made from the template does not receive updates by itself. Copy these files into it: `00_system/vault_conventions.md` (or only its §2, §4, §5, §6 and §8 if you changed yours), `.claude/hooks/validate_frontmatter.py`, `CLAUDE.md` (the two lines under *Writing rules*), and the `day-close`, `inbox`, `ingest` and `interview` skills in `.claude/skills/`.

- **The validator is stricter.** It now rejects a `summary` longer than 400 characters and an `up` that starts after line 16. Run `python .claude/hooks/validate_frontmatter.py --all` once: shorten each listed summary to one sentence (move the rest into the note, under its title) and move `up` above the long type-specific properties.
- **Closed tasks move out.** `/day-close` now moves each task it closes to `<note>_closed_tasks`. Older `[x]` tasks can stay where they are, or move the same way when you next touch the note.

### Added

- Structure rules in `vault_conventions` §6 (*Splitting and subdividing*): order follows hierarchy and meaning, not token savings; a note with sub-topics of its own is split into linked notes word for word, never summarized; long histories become period notes (`<note>_history_YYYY_MM_DD_to_MM_DD`); a project with ~5 satellite notes gets its own `hub_<project>`, and a job gets `hub_<employer>_job` with the job note `<employer>_job`.
- Naming patterns (§2): satellites share the note's name as a prefix (`<note>_closed_tasks`, `<note>_history_<period>`), and notes of the same kind under one project are `<project>_<kind>_YYYY_MM_DD_<topic>` (`acme_meeting_2026_03_04_kickoff`), so they sort by date and the topic tells them apart.
- Closed tasks leave the note (§4): done and dropped tasks move word for word to `<note>_closed_tasks`, newest first.
- A release workflow (`.github/workflows/release.yml`, `.github/scripts/release_notes.py`): pushing a `vX.Y.Z` tag publishes a release with this file's section for that version and the marketplace zip with its SHA-256. It stops if the tag doesn't match `.claude-plugin/plugin.json` or the changelog has no section for it.

### Changed

- Hubs (§6): work and project hubs have **Active**, **Planned / in pipeline**, **Paused / dormant**, **Done** and **Sub-hubs**, and a `done`, `cancelled` or `archived` note never sits under Active; hubs of people, places, events, hobbies, media or knowledge are organized by category, with past items last under `Past`. The root note's Active may be grouped into areas, work projects and personal projects.
- `summary` is one sentence of ~300 characters at most, and the standard keys come first so the first 16 lines show `type`, `status`, `summary` and `up` (§5).
- The size limits (§8) are signals to look for sub-topics to split out, never a reason to cut text; a long `profile` section moves to its own `profile_<topic>` note.
- `/inbox` and `/ingest` add the note to the right section of its hub (Active, or its category); `/interview` splits a long profile section into its own note.
- `CLAUDE.md` and the `second-brain-setup` references carry the same rules.

## [1.1.0] — 2026-10-26

### Upgrading from 1.0.0

- **Deadlines need the `📅` marker.** A task is a deadline only when it ends with `📅 YYYY-MM-DD` (`- [ ] Pay rent 📅 2026-11-05`). A bare date inside a task is now context and is ignored (before, `CV sent 2026-10-23` appeared as overdue). The `due` property is unchanged.
- Re-run `install.py` once to register the new `prompt` hook (it does nothing until you set `VAULT_DAY_CLOSE_HOUR`).
- Optional: the `author` values now live in a table in `00_system/vault_conventions.md` (§5). Add a row there for each AI agent you use.

### Added

- `/day-close`: end-of-day review that checks open tasks against evidence (session log, commits, GitHub), closes what is done and previews tomorrow's brief.
- Optional reminders for it: a Claude Code hook (`VAULT_DAY_CLOSE_HOUR`) and a Telegram message (`DAY_CLOSE_ENABLED`, same bot, `BRIEF_LANG` and `BRIEF_TIMEZONE` as the brief).
- `AGENTS.md` with the non-negotiable rules and a table that translates Claude-only features for other agents; `GEMINI.md` and `QWEN.md` pointers; `00_system/connecting_ai_agents.md`.
- "One task, one note" rule.
- `skills/second-brain-setup/`: the template packaged as a single `SKILL.md` skill for agent marketplaces (guide, references and a read-only prerequisites check), with `marketplace/build_zip.py` to build the zip. It holds no hooks or installer: it points to this repository.
- Claude Code plugin marketplace: `/plugin marketplace add CrisLottz/obsidian-claude-second-brain`, then `/plugin install second-brain-setup --marketplace CrisLottz/obsidian-claude-second-brain`.
- CI: scripts compile, notes pass the validator; on the upstream repo, a privacy scan for secrets and personal data (`.github/scripts/privacy_scan.py`, which you can also run by hand).

### Changed

- The morning brief shows each task once, in its most urgent section (overdue, next 7 days, to-do *Now*, project next step) and lists every active project.
- The validator reads the allowed `author` values from `vault_conventions.md`.
- Obsidian hides the instruction files, session logs and archived briefs from link suggestions.

## [1.0.0] — 2026-10-22

First public release.

- Vault skeleton: six areas with hubs, conventions, templates for 20 note types, Obsidian Bases views and Web Clipper template.
- Claude Code layer: hooks (session start, validate on edit, commit and push on stop), a global installer with `--uninstall`, and the skills `/inbox`, `/ingest`, `/new-project`, `/weekly-review`, `/journal-close`, `/interview`.
- Telegram morning brief with GitHub Actions, no LLM and no tokens; opt-in schedule, language, time zone and archive configured with repository variables.
- Security hardening: the stop hook commits only the AI's own changes and never `.claude/`, `.github/` or `.obsidian/`; the chat id is never discovered and used automatically; pinned actions and Dependabot.
- README in English and Spanish with a step-by-step setup.
