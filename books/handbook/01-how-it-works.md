# How the library works

This library keeps a readable record of the work you do with Claude and in your code, so that losing a laptop never means losing the story.

## Three copies, one source

- **GitHub is the library.** Every book is a folder of plain text files in your own library repo. If Claude disappeared tomorrow, the books would still be there and still be readable.
- **This page is the reading room.** It is built from those files, as the comfortable way to browse and search them.
- **The offline copy is the spare key.** One file, `Bookworm-Library.html`, holds the whole library. It opens in any browser with no internet and no Claude. A fresh one is made every time the library changes.

## How a book is laid out

Every book follows the same order, so you always know where to look.

1. **Executive summary.** The whole thing on one page.
2. **Where things stand.** What is live, what is in progress, what is waiting on you, and how to pick the work back up.
3. **Recovery sheet.** Where the code, accounts and keys live. Never the passwords themselves.
4. **History.** What happened, oldest first.
5. **Reference pages.** The details worth keeping, such as prices or how a product is built.
6. **Sources.** Exactly what each page was written from.

## Series and covers

- **A series** groups books that belong together, such as a business and the client projects big enough for their own book.
- **Every project book wears its project's own colors and fonts,** so you can spot it on the shelf at a glance. The library's own books, like this handbook, wear the library's colors.

## How things get in

- **Every night,** at the time you chose in setup, the bookworm does a round on its own.
- **Code:** it reads the commit history of the repos each book watches.
- **Claude Code sessions:** where it can see them, it reads your sessions and files what matters under the right book.
- **Other chats and loose notes:** leave a note at the front desk, or say "file this to the library" in any Claude Code session.

## New books need your say

The bookworm never starts a new book on its own. When it finds work that fits no book on the shelf, it leaves a suggestion at the front desk. You approve it or leave it out. Books you have approved are kept up to date without asking.

## The briefing

Each time you open the library, it tells you what changed since your last visit on that device. The full list is under Recent updates.

## Finding things

- **Search** looks through every page of every book as you type.
- **Ask the bookworm** sends your question, with the most relevant passages, to Claude and answers from your own books. It only works in the online library.

## Keeping the offline copy fresh

1. In the online library, press **Take a copy home**.
2. Save the file somewhere that is not your laptop: your phone, a cloud drive or a USB stick.
3. Do it again after big updates. The file shows the date it was made.

The same file is always at the top level of your library repo.
