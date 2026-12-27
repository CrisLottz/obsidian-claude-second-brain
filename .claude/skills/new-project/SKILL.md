---
name: new-project
description: Create a project note wired into the vault — template, hub, root note and code repository pointer. Use when the user starts a new project or asks to register one.
argument-hint: "<project name>"
---

# New project

> **Paths:** every path in this skill is relative to the vault root (its path is in the global `~/.claude/CLAUDE.md`). This skill also works from sessions opened in other folders: there, use full paths and run Git as `git -C <vault> …`.

Project name: `$ARGUMENTS` (ask for it if empty).

1. Ask the user, in one message, only what you can't infer:
   - Goal in one or two sentences, and what "done" looks like.
   - Personal project (`03_projects/`, `hub_projects`) or work (`02_work/`, `hub_work` or one of its sub-hubs)?
   - GitHub repositories (`owner/name`), if any — a project can have several (e.g. API + web client).
   - Status: `idea`, `planned` or `active`; for something that already exists, any state in `vault_conventions` §5, "Project states" (`done_static` if it needs no upkeep, `done_maintained` if it does).
2. Search the vault for existing notes about it (name, aliases, related terms). If one exists, update it instead of duplicating.
3. Create the note from `00_system/templates/tpl_project.md`:
   - File name: `snake_case`, unique.
   - YAML: `author: ai`, `repo` (list of `owner/name`; this is how sessions opened in those repos find the note), `summary`, `up` = the hub, first alias = display name.
   - Fill **Goal** and **Current state** from the user's answers. Under **Next steps** write only the tasks they named and remove the template's empty `- [ ]`; propose any other in your reply (`vault_conventions` §4).
4. Add it, with a one-line description, to the hub section of its state (create the heading if it is missing): **Active** (`active`, `blocked`), **Planned / in pipeline** (`idea`, `planned`), **Paused / dormant** (`paused`), **Maintained** (`done_maintained`) or **Done** (`done`, `done_static`).
5. If the status is `active` or `done_maintained`, also add or update its line in the **Active** or **Maintained** section of `00_home.md`.
6. If the repo is local and has no `CLAUDE.md` or docs folder, mention it; don't create files outside the vault without asking.
7. Append one line to the session log.
