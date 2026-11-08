# QBank

The shared copy of John's ME board-exam study files, kept in step between the PC and the QBank phone app.

| Folder | What it holds | Written by |
|---|---|---|
| `app/` | The app the phone downloads (`manifest.json` lists every file and its hash) | PC, `SYNC.bat` |
| `bank/` | A readable copy of `MASTER Question Bank.xlsx`, one file per subject area, one card per line | PC, `SYNC.bat` |
| `notes/` | The Obsidian vault (`PROJECT` folder): every note and the images the notes use | PC, `SYNC.bat` |
| `sync/` | What the phone sends: card edits, flags, suspended cards, stars, notes and review progress | Phone |

The workbook on the PC stays the master copy of the bank. A card edited on the phone travels:
phone, then `sync/phone-edits.json`, then `SYNC.bat` writes it into the workbook (after asking), then `bank/` and `app/` are rebuilt, and the phone drops its own copy of the edit once the bank says the same thing.

Nothing here is edited by hand.
