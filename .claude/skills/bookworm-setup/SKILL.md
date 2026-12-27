---
name: bookworm-setup
description: First-time setup of a Bookworm Library copied from the starter template. Use when the owner says "set up my library", "set up the bookworm", or when library.json still has the placeholder owner_repo or an empty artifact_url.
---

# Set up a Bookworm Library

You are setting up a fresh copy of the Bookworm starter for its new owner. Work through these steps in order. Ask the owner only what the steps ask; keep each question short. Follow the hard rules in `CLAUDE.md` throughout.

## 1. Check this is their own copy

Run `git remote get-url origin`.

- If it points at `Lenceapp/bookworm-starter`, stop. Tell the owner to press **Use this template** on GitHub, create their own repo from it, **make it private** (the library will hold their project details), and open that repo in Claude Code instead.
- If the repo is public, warn the owner once that a library is meant to be private, and suggest switching it to private in the repo's GitHub settings.

## 2. Ask the owner a few things

1. What to call the library (default "Bookworm Library").
2. Which GitHub repos the bookworm should watch. If you can list their repos, offer the list to pick from.
3. Whether it should read their Claude Code sessions each night (only possible in Claude Code on the web, where session tools exist).
4. What time the nightly round should run, and their time zone.
5. Whether the bookworm may push each round straight to `main` of this library repo.
6. Whether to keep the example book "Maple Street Bakery" for now.
7. Anything personal it must never read (family, health, money, legal matters are skipped anyway).

## 3. Fill in the library

- `library.json`: set `name`, set `owner_repo` to this repo's `owner/name`, keep `artifact_url` empty for now.
- `state.json`: set `last_round` to now (UTC), `push_to_main` to the owner's answer, and for each watched repo record its current default-branch SHA under `repos`, so the first round starts from today. If the owner wants the past read too, leave `repos` empty instead and the first round reads the history.
- `inbox/proposals.json`: remove the example proposal. Add one `new-book` proposal per project you can see in the watched repos (title, a plain "why", sources). **Do not create books yourself** (hard rule 2). The owner approves them at the front desk.
- If the owner said no to the example book, remove `example-bakery` from the shelf and delete `books/example-bakery/`. Only on a clear yes to removing it.
- `changelog.json`: replace the welcome entry with one dated entry saying the library was set up.
- Update `README.md`'s first lines to name the owner's library if they want.

## 4. Build and save

1. Run `python3 tools/build.py`. Fix anything it stops on.
2. Commit with a plain message such as "Set up the library" and push.

## 5. Create the online library

1. Publish `site/library.html` as a new artifact with your artifact tool, titled with the library's name, and include `Bookworm-Library.html` as one of its files so "Take a copy home" works.
2. The page needs these runtime capabilities. Load the `artifact-capabilities` skill (or read the server's capability guide) before declaring them, and declare:
   - `db`: the front desk database, with collections `decisions` and `desk`, private to the owner.
   - `downloads`: for "Take a copy home".
   - `sample`: for "Ask the bookworm", which asks Claude a question about the books.
3. Save the artifact's URL in `library.json` → `artifact_url`, rebuild, commit and push.

## 6. Schedule the nightly round

Create a scheduled task that fires **into this same session** (so it can reach the repos and sessions this session can), at the owner's chosen time in their time zone, named "Bookworm nightly round", with this prompt:

> Scheduled nightly library round. Nobody is watching live, so work start to finish without asking questions. Do a round exactly as CLAUDE.md in the library repo describes in "A round, step by step", under its hard rules. Before starting, pull the library repo. If a watched repo is missing from this machine, attach and clone it. Read only sessions updated after state.json last_round, and never this conversation's own scheduled turns. If nothing is new and the front desk is empty, change nothing, commit nothing, publish nothing, and say "Library: nothing new tonight." When finished, send a short push notification: which books changed and the update that matters most, what is waiting at the front desk, and anything you could not do.

Record the task's id in `state.json` → `scheduled_tasks`. If this environment cannot create scheduled tasks, tell the owner they can still say "update the library" in any session.

## 7. Hand over

Tell the owner, in a few lines:

- The link to their online library, and that it starts private to them.
- That suggested books are waiting at the front desk to approve or decline.
- When the first nightly round will run.
- That the offline copy, `Bookworm-Library.html`, is in the repo and should be saved somewhere off their laptop.
