# Bookworm Library

**A private library of everything you build, kept up to date by Claude while you sleep.**

Every project you work on gets its own book: what it is, where things stand, how to recover it if your laptop dies, and its full history. Each night a Claude agent, the bookworm, reads your GitHub repos and your Claude Code sessions, files what's new into the right book, and sends you a short summary. You read it all in a cozy online library in Claude, or in a single offline file that opens in any browser.

Made by CEJ · [On The Web](https://ontheweb.lence.app). Free to use.

## What you get

- **A book per project,** in the project's own colors and fonts, with the same pages every time: Executive summary, Where things stand, Recovery sheet, History, Sources.
- **A nightly round.** The bookworm reads new commits and sessions, updates the books, rebuilds the library and pushes it to GitHub.
- **A front desk.** New projects become suggestions you approve or decline. Leave notes for the bookworm to file.
- **An offline copy.** `Bookworm-Library.html` is the whole library in one file, with no internet or Claude needed.
- **Hard rules.** It never stores passwords or keys, never writes to your other repos, never invents, and leaves personal material alone.

## Get your own

1. Press **Use this template** on GitHub and create your own repo. **Make it private**: your library will hold your project details.
2. Open your new repo in [Claude Code](https://code.claude.com), ideally Claude Code on the web so the nightly round can run without your computer.
3. Type `/bookworm-setup`. Claude asks a few questions (which repos to watch, what time to run), creates your online library and schedules the nightly round.
4. Approve your first books at the front desk.

Needs a Claude plan with Claude Code, a GitHub account, and Python 3 (the build uses only the standard library).

## How it works

| Path | What it is |
|---|---|
| `CLAUDE.md` | The bookworm's rulebook: how a round works and the hard rules |
| `.claude/skills/bookworm-setup/` | The first-time setup |
| `books/<book>/` | One folder per book: `book.json`, numbered Markdown pages and a `sources/` folder |
| `inbox/proposals.json` | Suggested books waiting for your approval |
| `changelog.json` | Every update, which drives the "what changed" briefing |
| `state.json` | What the bookworm has already read |
| `library.json` | The library's name, repo, shelf order and online address |
| `tools/build.py` | Builds `site/library.html` (the online page) and `Bookworm-Library.html` (the offline copy) |
| `tools/template.html` | The library page itself |

Rebuild any time with:

```bash
python3 tools/build.py
```

The build stops if it finds anything that looks like a password or key.

## The example book

The starter ships with **Maple Street Bakery**, a made-up project, so you can see what a real book looks like. Setup offers to remove it.

## License

MIT for the code (see `LICENSE`). The fonts are under the SIL Open Font License 1.1 (see `tools/fonts/OFL.txt`).
