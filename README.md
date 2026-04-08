# Markdown Note-Taking App

A command-line note-taking app built with Python.
Notes are written in Markdown, stored as individual `.md` files,
and displayed with formatting in the terminal using the `rich` library.

---

## Example Output

```
=== Notes App ===
1. New Note
2. View All Notes
...

                    Your Notes
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ Title        ┃ Preview             ┃ Last Modified       ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ Python Tips  │ Use list comprehe…  │ 2025-11-01 09:30:00 │
│ Shopping     │ - Milk              │ 2025-11-01 09:28:00 │
└──────────────┴─────────────────────┴─────────────────────┘
```

---

## Requirements

- Python 3.7+
- `rich` — for terminal formatting and tables

---

## Setup & Run

**1. Install dependencies**

```bash
pip install rich
```

Or with the requirements file:

```bash
pip install -r requirements.txt
```

**2. Run the app**

```bash
python main.py
```

The `notes/` folder is created automatically on first run.

---

## Project Structure

```
notes_app/
│
├── main.py        # CLI menu and user interaction
├── notes.py       # Note logic (create, update, rename, search)
├── storage.py     # File I/O — reading and writing .md files
├── renderer.py    # Terminal display using rich
├── requirements.txt
│
└── notes/         # Auto-created — your notes live here as .md files
    ├── python_tips.md
    └── shopping_list.md
```

---

## Menu Options

| Option       | What it does                                                    |
|--------------|-----------------------------------------------------------------|
| New Note     | Create a note with a title and multiline content                |
| View All     | Show a table of all notes with title, preview, and date        |
| Open Note    | Display a note with Markdown formatting applied                 |
| Edit Note    | Replace the content of an existing note                         |
| Rename Note  | Give a note a new title — content and timestamps are preserved  |
| Delete Note  | Permanently delete a note after confirmation                    |
| Search Notes | Find notes by keyword in title or content                       |

---

## Writing Notes

When creating or editing, type your content line by line.
Type `DONE` on a new line by itself to finish.

```
Enter note title: Python Tips
Type your content. Enter 'DONE' on a new line when finished.
# Key Concepts
- List comprehensions are faster than loops
- Use f-strings for formatting
**Remember** to read the docs
DONE
```

---

## Supported Markdown

| Syntax          | Displayed as          |
|-----------------|-----------------------|
| `# Heading`     | Bold yellow heading   |
| `## Heading`    | Bold magenta heading  |
| `- item`        | Green bullet point    |
| `* item`        | Green bullet point    |
| `**bold text**` | Bold white text       |
| Plain text      | Normal terminal text  |

---

## File Format

Each note is saved as a `.md` file with a metadata header at the top:

```
---
title: Python Tips
created_at: 2025-11-01 09:30:00
updated_at: 2025-11-01 10:15:00
---

# Key Concepts
- List comprehensions are faster than loops
```

The header block stores metadata so no separate database is needed —
each file is completely self-contained.

---

## How Filenames Work

Titles are converted to safe filenames automatically:

```
'My Shopping List!' → my_shopping_list.md
'Python Tips'       → python_tips.md
'My Note: Part 1'   → my_note_part_1.md
```

Rules: lowercase → spaces to underscores → strip special characters.
Two titles that produce the same filename (e.g. `My Note` and `My  Note`)
are treated as duplicates — the app will tell you before overwriting.

---

## Input Validation

| Field      | Rule                                                        |
|------------|-------------------------------------------------------------|
| Title      | Cannot be blank — checked before entering content           |
| New title  | Cannot already exist when creating or renaming              |
| Old title  | Must exist when opening, editing, renaming, or deleting     |
| Keyword    | Cannot be blank — blank matches everything which is useless |

---

## Limitations

- Only supports **top-level Markdown** — no tables, code blocks, or nested lists
- No undo — deleting a note is permanent
- Titles that differ only in special characters may collide on disk (e.g. `Note!` and `Note?` both become `note.md`)
- No sorting options — notes are listed alphabetically by filename

---

## .gitignore

```
notes/
__pycache__/
```

Your personal notes don't belong in a public repository.

---

## Possible Future Improvements

- **Undo delete** — move deleted files to a `.trash/` folder instead of deleting immediately, with a restore option
- **Sort options** — let the user sort the note list by title, created date, or last modified
- **Tags** — add a `tags:` field to the metadata header and filter notes by tag
- **Code block rendering** — detect triple backtick fences and display them in a styled panel using `rich.syntax`
- **Note templates** — a "New from template" option that pre-fills content with a structure (e.g. meeting notes, daily journal)
- **Word count** — show word and line count when opening a note
- **Export** — copy a note's content to clipboard or export all notes to a single combined file

---

## License

This project is open source and free to use under the MIT License.

---

## Author

Built as a beginner Python project to practice file I/O,
Markdown parsing, terminal UI with `rich`, and building
a multi-file application without a database.
