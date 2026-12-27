---
title: Vault conventions
type: system
status: active
author: ai
created: 2026-10-22
updated: 2026-12-27
summary: Source of truth for folder layout, file naming, links, dates, YAML schema (type/status/author/up), hubs, inbox and size limits in this vault.
up:
  - "[[00_home]]"
tags: [system, conventions]
aliases: [Vault conventions]
---

# Vault conventions

Every human or AI that writes to this vault follows these rules. If a rule here conflicts with an older note, this file wins. Change them freely — but change them **here first**, because the validator reads the allowed values from this file.

## 1. Folders (max 2 levels)

| Folder | Holds | Main hub |
|---|---|---|
| `/` (root) | `00_home.md`, `CLAUDE.md` (Claude Code rules), `AGENTS.md` (the same rules for every other AI agent), `GEMINI.md` and `QWEN.md` (3-line pointers to `AGENTS.md`), `README.md`, `LICENSE` | — |
| `00_system/` | These conventions, `connecting_ai_agents`, `templates/`, AI session logs, `briefs/` (archived morning briefs), Web Clipper template, maintenance view | — |
| `01_inbox/` | Raw, unprocessed captures (see §7) | — |
| `02_work/` | Jobs, employers, clients, freelance work, career | `hub_work` |
| `03_projects/` | Projects you build for yourself | `hub_projects` |
| `04_knowledge/` | What you know and study; bookmarks; learning backlog | `hub_knowledge` |
| `05_life/` | Health, fitness, nutrition, hobbies, practical skills | `hub_life` |
| `06_media/` | Books, movies, music, series, games | `hub_media` |
| `07_personal/` | Profile, to-do, wishlist, money, diary, people | `hub_personal` |
| `99_assets/` | Images only | — |

- Each main hub lives at the top of its folder.
- Each **first-level sub-hub** may get its own subfolder holding the sub-hub and its notes: `07_personal/people/hub_people.md`.
- **Deeper sub-hubs never get folders**: they are notes inside their first-level ancestor's subfolder. Two folder levels is the maximum.
- Folders say where a file is stored; hubs say what it relates to. A note lives in one folder but can be linked from many hubs.

## 2. File names and display names

- Lowercase `snake_case`, no spaces, accents or dots: `hub_projects.md`. Use one language for file names (English by default).
- Names must be unique across the whole vault (links depend on it).
- Fixed patterns:
  - Hubs: `hub_<area>.md`.
  - Monthly series: `<series>_YYYY_MM.md` — `diary_2026_10`, `money_2026_10`, `claude_log_2026_10`, `brief_2026_10`.
  - AI session log: `00_system/claude_log_YYYY_MM.md`, `type: log`, `up: "[[00_home]]"` (created from `tpl_log` the first time the AI logs in a month).
  - Satellites of a note share its name as a prefix, so they sort together and the suffix says how they differ: `<note>_closed_tasks` (§4), `<note>_history_<period>` (§6).
  - Several notes of the same kind under one project or employer: `<project>_<kind>_YYYY_MM_DD_<topic>` — `acme_meeting_2026_03_04_kickoff`, `acme_meeting_2026_03_11_budget_review` — so they sort by date and the topic tells them apart.
- `title` holds the human-readable name, as it is (with accents, capitals, proper names).
- **The first item of `aliases` is the display name** — the name the morning brief shows. Write it in the language you want to read; for proper names it is the same name. Other aliases follow it.
- Open tasks (`- [ ]`) are also shown in the brief: write them in the language you want to read.

## 3. Links

- Use `[[wikilinks]]`. They resolve by file name, so moving a note between folders never breaks them.
- Renaming a file outside Obsidian (terminal, agent) breaks links: after any rename, replace every `[[old_name]]` and `[[old_name|...]]` in the vault, including `up` properties.
- Every link inside a hub carries a one-line description: `- [[note_name]] — what is inside and when to open it.`
- No Dataview or other dynamic queries in hubs; links must be literal text so an AI reading the raw file sees them.
- Links go both ways: a note points up to its hub with `up` (§5), and the hub lists the note. When one side is added, add the other.

## 4. Dates

- Stored in ISO format everywhere: `2026-10-22` in YAML, `2026_10` in file names.
- Free text inside a note (e.g. the diary) may use any date format.
- **Deadlines:** mark them with `📅 YYYY-MM-DD` at the end of an open task (`- [ ] Pay rent 📅 2026-11-05`) or use the `due` property. Only those count as deadlines: any other date in a task is context (`CV sent 2026-10-23`). The morning brief lists the ones due in the next 7 days and the overdue ones (open tasks with a past `📅`, unfinished notes with a past `due`); don't repeat the date in the task text.
- **One task, one note.** A task lives only in the note it belongs to (the project, plan or person note); never copy it into the to-do list or into a second note with other words. The to-do list holds only tasks with no other home. The brief shows each task once, but it can't tell that two different wordings are the same task.
- **Only the owner's own actions are tasks.** Work that belongs to someone else, and waiting for a reply, are not tasks: write them as context in the note's Current state, or as `waiting_on` when they block the whole project (§5).
- **The AI adds no task without the owner's OK.** It never writes an open task that nobody asked for: it proposes it in its reply and adds it after a yes. Closing or updating existing tasks needs no question.
- **Closed tasks leave the note.** A project or living note keeps only its open tasks under Next steps. Done and dropped tasks move, word for word, to `<note>_closed_tasks` (`type: list`, `up` = the note or its sub-hub), newest first, and Next steps links to it. A history note (`<note>_history_*`) may keep its closed tasks as part of the history.

## 5. YAML frontmatter

Every note starts on line 1 with:

```yaml
---
title: Human-readable title
type: note            # see list below
status: draft         # see list below
author: human         # human | ai | mixed
created: 2026-10-22
updated: 2026-10-22
summary: One sentence an AI can read to decide whether to open the file.
up:                   # parent hub(s); always a list, even with one item
  - "[[hub_knowledge]]"
tags: []
aliases: []           # first item = display name (§2)
---
```

Optional properties:

| Property | Used by | Value |
|---|---|---|
| `repo` | project | List of GitHub `owner/name` of its code repos; never local paths. Sessions opened in those repos find the note through it |
| `period` | journal, finance, log | `YYYY-MM` |
| `due` | assignment, project | `YYYY-MM-DD` |
| `waiting_on` | project, assignment (`blocked`) | Who or what it is waiting for |
| `review` | project (`paused`) | `YYYY-MM-DD`, the day to resume it or cancel it |
| `source` | resource | URL of the original |
| `medium` | review | `book` \| `movie` \| `series` \| `album` \| `game` |
| `creator` | review | Author, director, artist or studio |
| `rating` | review | 1–5 |
| `relationship` | person | Free text: family, friend, partner, coworker, client… |

**Key order:** keep the order of the block above. Short one-line optional properties (`repo`, `period`, `due`, `medium`…) may sit right after `summary`; long ones (multi-line lists, many fields of one type) go after `aliases`. That way the first 16 lines of any note show its `type`, `status`, `summary` and `up`; the validator rejects an `up` that starts after line 16.

**`summary`:** one sentence, at most ~300 characters (the validator rejects more than 400): what the note is and when to open it. History, dates and status updates go in the body (Current state, or the opening paragraph under the H1), never in the summary.

YAML rules: a value containing `: ` or ` #` must be wrapped in double quotes. Wikilinks in YAML are always quoted (`- "[[hub_name]]"`): unquoted, YAML reads `[[...]]` as a nested list. `up`, `tags` and `aliases` are always lists. Property types (text, date, list…) are fixed for Obsidian in `.obsidian/types.json`; Web Clipper can import the same file. Templates for every note type (all but `profile`, `inbox`, `template` and `system`) live in `00_system/templates/tpl_<type>.md`; inside their frontmatter, template variables are always quoted (`title: "{{title}}"`). Edit templates in Source mode.

Validation: `.claude/hooks/validate_frontmatter.py` checks every note the AI edits in Claude Code against this file (allowed values are read from the tables below). Run `python .claude/hooks/validate_frontmatter.py --all` to audit the whole vault.

### `up` — where the note hangs in the graph

- Every note has `up` except `00_home`.
- Main hubs point to `[[00_home]]`; sub-hubs point to their parent hub; regular notes point to the hub(s) that list them.
- `up` lets an AI climb from any note to its context without searching: note → sub-hub → hub → root.
- Inbox notes may leave `up` empty until they are processed (§7).

### `type` — what the note is

| Value | Use for |
|---|---|
| `hub` | Index note that maps an area or topic (including `00_home`) |
| `project` | A project with a goal and an end state |
| `note` | Atomic note on one concept, or a living note about one subject |
| `reference` | Cheat sheet, command list, config snippet |
| `howto` | Step-by-step procedure / runbook |
| `incident` | Troubleshooting log of a specific failure and its fix |
| `decision` | Why something was chosen |
| `meeting` | Meeting notes |
| `course` | A course you are taking or took |
| `assignment` | Homework, exam, deliverable |
| `resource` | Summary of an article, video, paper or talk |
| `review` | Book, movie, album, series or game |
| `person` | Someone relevant in your life or work |
| `profile` | The full profile of the owner (`profile`) |
| `recipe` | A cooking or drink recipe |
| `routine` | A training program or practice routine |
| `list` | A living list kept up to date — to-do, wishlist, bookmarks, learning backlog |
| `journal` | Monthly diary file |
| `finance` | Monthly money file |
| `log` | Append-only monthly log — AI session log, training log, archived briefs |
| `idea` | Loose idea not yet a project |
| `inbox` | Raw capture waiting to be processed |
| `template` | Template in `00_system/` |
| `system` | Vault configuration and conventions |

### `status` — what state it is in

| Value | Meaning | Typical types |
|---|---|---|
| `idea` | Not started, just a thought | project, idea |
| `planned` | Committed, not started / want to read-watch | project, course, assignment, review, hub |
| `active` | In progress / currently reading-watching / in use | project, course, review, hub, list, log, routine, person, journal, finance, incident, system |
| `paused` | On hold by choice | project, course, hub, routine |
| `blocked` | Waiting on another person or a third party (`waiting_on` says who or what) | project, assignment |
| `done` | Finished for good, with no product left to look after | project, course, assignment, review, incident, meeting |
| `done_static` | Finished and in real use; it always does the same thing and needs no upkeep | project |
| `done_maintained` | Finished and in real use, but someone has to look after it or it will keep growing | project |
| `cancelled` | Abandoned or dropped | project, assignment, review |
| `archived` | Kept for history, no longer relevant | any |
| `draft` | Content incomplete | note, reference, howto, resource, recipe, decision, profile |
| `evergreen` | Mature, trusted content | note, reference, howto, recipe, decision |
| `outdated` | Known to be stale; needs review | note, reference, howto |
| `unprocessed` | Not yet triaged | inbox |

Only these values are valid. To add one, add it here first.

`status` describes a whole note. Day-to-day tasks are not notes: they are checkboxes (`- [ ]` open, `- [x]` done, `- [-]` dropped) with an optional `📅` date (§4), and they have no `status`.

### Project states

- **`active`** — being built now: a first version, or a big feature of a finished one. An alpha or a beta is still `active`, even with testers. There is no limit on how many projects are active.
- **Ready for real use** is what turns `active` into one of the two `done_*`: someone already does real work with it, and that someone can be you, once you have checked that it is ready. Testers trying it out don't count.
- **`done_static`** — it does its job and won't change: a calculator, a script that does one thing, a printed guide. Test: *untouched for two years, it still works and nobody is waiting for you.*
- **`done_maintained`** — the current version is complete and works on its own, but it takes passive attention: it depends on online services or libraries that change, it has users or business rules, or more versions are planned. Test: *abandoned, it breaks, goes stale or lets someone down.*
- **`done`** alone — it ended and left no product: a course, a job search, a move, a one-off script.
- **Reopening:** a `done_*` project goes back to `active` only while something big is being built, then returns to its `done_*`. Small fixes don't reopen it. A `done_static` project that starts to need care becomes `done_maintained`.
- **Open tasks:** normal in `done_maintained` (upkeep, ideas for the next version). `done` and `done_static` should have none: do or drop the leftovers, and if they are upkeep, the project is `done_maintained`.
- **`blocked`** needs `waiting_on`. If the next step is your own (an account to create, a decision), the project is `active` or `paused`, not blocked.
- **`paused`** may have `review`, the date to resume it or cancel it.
- **30 days without progress** in an `active` project: `/weekly-review` asks whether to pause it.

### `author`

| Value | Who |
|---|---|
| `human` | Written by you |
| `ai` | Created by an AI |
| `mixed` | Written by you and later edited by an AI — the AI switches `human` → `mixed` when it edits a note |

Only these values are valid (the validator reads this table). If you work with several AI agents and want to tell them apart, add a row per agent (`gemini`, `codex`…) before it writes notes.

## 6. Hubs, notes and the root note

### Root note (`00_home.md`)

Loaded in every AI session (through the global instructions). It stays short (~150 lines) and has, in this order:

1. **Profile** — a ~25-line summary of who you are and your current goals, plus a link to the full `profile`.
2. **Active** — main hubs and projects that need attention now, each with a one-line description. When it grows, group it (`### Areas`, `### Work projects`, `### Personal projects`); a project's history lives in its own note, not in this line.
3. **Maintained** — `done_maintained` projects, one line each. `done_static` and `done` ones are listed only in their hub.
4. **Paused / dormant** — hubs and projects not being worked on. Nothing is deleted: items move between Active and Paused as priorities change.

### Three kinds of notes under a hub

- **Hub** — an index of several notes or sub-hubs.
- **Living note** — a single document kept up to date (`todo`, `wishlist`, `profile`). Usually `type: list`, `note` or `profile`.
- **Monthly series** — one note per month (`diary_YYYY_MM`, `money_YYYY_MM`). The sub-hub lists the months under **Months**, newest first.

### Hub layout

- **Hubs of work and projects** (areas, employers, clients, projects): **Views** (optional, `.base` files), **Active**, **Planned / in pipeline** (committed, not started), **Paused / dormant**, **Maintained** (`done_maintained` projects), **Done** (`done_static` and `done` projects, closed meetings, history and closed-task notes), **Sub-hubs**. Same Active/Paused logic as the root: a note under Active is in use or in progress; `done`, `done_static`, `done_maintained`, `cancelled` and `archived` notes never sit there.
- **Hubs organized by category** (people, places, events, hobbies, media, knowledge): the sections are the categories (circle, year, genre, kind…), not states. Inside each category, past or archived items go last under a `Past` sub-heading; there is no Active heading holding everything.
- **Monthly-series sub-hubs** list their months under **Months**, newest first (grouped by year when the list grows).

### New sub-hubs (bottom-up)

- Do not create a hub for a topic in advance. When ~10 notes under a hub share a topic, promote it: create `hub_<topic>.md` (following the subfolder rules of §1).
- The new sub-hub sets `up` to its parent; the parent lists it under **Sub-hubs**; the grouped notes change their `up` to the sub-hub and leave the parent's list.
- A project with many notes can become its own sub-hub the same way: once it has ~5 satellite notes (meetings, history, closed tasks, deliverables), create `hub_<project>`; the project note and its satellites set `up` to it, and the parent hub lists the sub-hub instead of each satellite.
- The same goes for a job: the employer's hub keeps the projects, and a `hub_<employer>_job` gathers the job note (`<employer>_job`: role, terms, current state) with its contract, hiring and onboarding notes. Every job then looks the same.

### Splitting and subdividing

- Structure follows hierarchy, meaning and the links between contexts, not token savings. When a note holds material for sub-topics of its own (a long history, a group of related sections, a period, a person's chats), split it into sub-notes; do the same inside each sub-category, at any level.
- Splitting moves text word for word: nothing is summarized, shortened or dropped. Where the text was, the parent keeps a one-line pointer (`→ [[child_note]] — what it holds`); the child sets `up` to the parent (or its sub-hub) and gets a one-line description in the hub.
- The size limits of §8 are signals to look for those sub-topics, not reasons to cut text.
- **History by period:** a long history becomes an index note (`<note>_history`) that lists period notes named `<note>_history_YYYY_MM_DD_to_MM_DD` (or `_YYYY_MM` for a whole month), oldest first; each period note links the previous and the next one. A person's long history splits the same way (`<person>_history_<period>`); a person never gets a hub of their own.

## 7. Inbox: create first, organize later

- New notes land in `01_inbox/` (Obsidian is configured to do this). You never have to decide where a note goes while writing.
- Inbox notes need no YAML; if they have it, it is `type: inbox`, `status: unprocessed`.
- Processing an inbox note (`/inbox`) means: rename to `snake_case`, fill the full YAML, move it to its folder, and add it with a description to its hub(s). Fragments that belong to an existing note get merged into it instead.
- The inbox should be emptied regularly; a note sitting there is invisible to the graph.
- Web Clipper saves articles here as `type: resource`, `status: unprocessed` (template: `00_system/web_clipper_resource.json`).

## 7b. Bases (table views)

- `.base` files are views for humans: `projects.base`, `media.base`, `people.base`, `maintenance.base`.
- They read the YAML of the notes, so the data stays visible to AIs. Hubs never depend on a Base: they keep their literal links.

## 8. Size limits

Measure prose in words, not lines (a paragraph is one line in Markdown). Past a limit, look for sub-topics to split out (§6, "Splitting and subdividing"); never summarize to fit.

| Kind | Limit |
|---|---|
| Root note / hub | ~150 lines |
| Regular note | ~2,000 words; split into linked notes beyond that |
| `profile` | ~12,000 words; past that, each long section moves to its own `profile_<topic>` note, linked from `profile` |
| Monthly diary | ~10,000 words; split into halves (`diary_YYYY_MM_a/_b`) beyond that |

## 9. Assets

- Images only, in `99_assets/`, compressed (WebP or JPG, aim for < 500 KB each).
- No PDFs, videos, ZIPs, ISOs or database dumps in the vault: store them outside and link to them. `.gitignore` blocks them.

## 10. Money notes

One file per month (`07_personal/money/money_YYYY_MM.md`, `type: finance`), one section per half-month, from `tpl_finance`. Amounts as plain numbers, any currency in its own column. There are no formulas: the AI calculates totals on request.

Row `status`: `pending` | `paid` | `cancelled`. The morning brief counts the `pending` rows of the current month.

## 11. Secrets

Never write passwords, API keys, tokens, private keys or full card numbers in any note. Last 4 digits of a card are fine.

## 12. Facts about the owner

What an AI writes or says about the owner's habits, relationships, hobbies or activities comes from their diary, their profile or what they said, never from a guess.

- **The past is not the present.** An old entry doesn't prove that a habit, an app or a relationship is still current.
- **Give the date of the last mention** when nothing says whether something continues today: *"Last mentioned on 2026-03-14 ([[diary_2026_03]]); nothing since then."*
