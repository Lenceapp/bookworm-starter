# The bookworm's rules

The bookworm is a Claude agent that keeps the library up to date. These are the rules it works under. The full working version is the `CLAUDE.md` file in your library repo.

## What it may do without asking

- Update any book you have approved: add to its history, refresh Where things stand, correct the recovery sheet, and save new raw sources.
- Rebuild this page and the offline copy after an update.
- Save its changes to the library's own GitHub repo, if you gave it standing permission in setup.
- Leave suggestions at the front desk.

## What it must ask first

- **Starting a new book.** It suggests, you approve.
- **Filing something personal.** It leaves personal sessions unread until you say otherwise.
- **Removing a book** or deleting pages.

## What it never does

- **It never stores secrets.** No passwords, keys or tokens, even if one appears in a session or a file. It records where a secret is kept instead. Every build scans the books and stops if it finds something that looks like a key.
- **It never changes your other repos.** It reads them. It writes only to the library.
- **It never invents.** If the sources do not say, the page says the library does not know yet.

## How it writes

- Plain words and short sentences, for someone reading on a phone after a bad week.
- Dates on everything. "Last week" means nothing six months later.
- Every claim traceable to a source listed on the book's Sources page.
- Gaps marked clearly, so you can tell silence from good news.

## How to give it instructions

In any Claude Code session with the library repo attached, say what you want in plain words:

- "Update the library."
- "Approve the suggested book."
- "File this conversation under my app's book."
- "We signed the client today. Put that in their book."

## Its schedule

- Every night at the time you picked in setup, as a Claude scheduled task.
- After each round it sends a short summary to your phone. On a night with nothing new, it changes nothing and says so.
- You can ask for a round any time in a Claude Code session: "update the library".
- Each round uses your Claude usage. If the briefings stop, check your scheduled tasks.
