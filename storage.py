from pathlib import Path
from datetime import datetime   # ✅ FIX 1: was "import datetime" which requires
import re                       #    datetime.datetime.now() — this lets us use datetime.now() directly


def get_notes_dir():
    """
    Returns the path to the notes/ folder as a Path object.
    Creates the folder if it doesn't exist yet.
    Uses the directory of this file as the base so the path is always
    correct regardless of where you run the script from.
    """
    base_dir = Path(__file__).resolve().parent
    notes_dir = base_dir / "notes"
    notes_dir.mkdir(exist_ok=True)
    return notes_dir


def title_to_filename(title):
    """
    Converts a note title into a safe filename.
    Steps: lowercase → spaces to underscores → strip non-alphanumeric → add .md
    Example: 'My Shopping List!' → 'my_shopping_list.md'
    Two different titles can produce the same filename (e.g. 'My Note' and 'My  Note')
    — note_exists() handles this naturally since it always goes through this function.
    """
    filename = title.lower()
    filename = filename.replace(" ", "_")
    filename = re.sub(r'[^a-z0-9_]', '', filename)
    filename += ".md"
    return filename


def save_note(title, content, created_at=None, updated_at=None):
    """
    Writes a note to disk as a .md file inside the notes/ folder.
    Metadata (title, timestamps) is stored in a header block at the top of the file
    between --- markers, similar to YAML front matter used in static site generators.
    This means no separate database is needed — each file is self-contained.

    created_at and updated_at are optional — both default to the current time
    if not provided (i.e. when creating a brand new note).
    When updating or renaming, pass the original created_at to preserve it.
    """
    filename = title_to_filename(title)
    notes_dir = get_notes_dir()
    file_path = notes_dir / filename

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if created_at is None:
        created_at = now
    if updated_at is None:
        updated_at = now

    header = (
        "---\n"
        f"title: {title}\n"
        f"created_at: {created_at}\n"
        f"updated_at: {updated_at}\n"
        "---\n\n"
    )

    file_path.write_text(header + content, encoding="utf-8")


def load_note(title):
    """
    Reads a note file from disk and returns it as a dictionary.
    Splits the file on '---' to separate the header block from the content.
    Parses each header line as 'key: value' using maxsplit=1 so colons
    inside the title value don't break parsing (e.g. 'My Note: Part 1').
    Returns: { title, created_at, updated_at, content }
    """
    filename = title_to_filename(title)
    notes_dir = get_notes_dir()
    file_path = notes_dir / filename

    text = file_path.read_text(encoding="utf-8")

    # Split into 3 parts: empty string before first ---, header, content
    _, header, content = text.split("---", 2)

    metadata = {}
    for line in header.strip().split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)   # maxsplit=1 keeps colons in the value safe
            metadata[key.strip()] = value.strip()

    return {
        "title"     : metadata.get("title"),
        "created_at": metadata.get("created_at"),
        "updated_at": metadata.get("updated_at"),
        "content"   : content.strip()
    }


def note_exists(title):
    """
    Returns True if a .md file for this title already exists on disk.
    Always goes through title_to_filename so the check is consistent
    with how files are actually saved.
    """
    filename = title_to_filename(title)
    notes_dir = get_notes_dir()
    return (notes_dir / filename).exists()


def list_notes():
    """
    Scans the notes/ folder and returns a summary list of all notes.
    Uses file_path.stem (filename without .md) to call load_note —
    this works because load_note converts it back through title_to_filename,
    and the real display title comes from the file's own metadata header.
    Returns a list of dicts with: title, created_at, updated_at, preview.
    """
    notes_dir = get_notes_dir()
    summaries = []

    for file_path in sorted(notes_dir.glob("*.md")):
        try:
            note = load_note(file_path.stem)
            summary = {
                "title"     : note["title"],
                "created_at": note["created_at"],
                "updated_at": note["updated_at"],
                "preview"   : note["content"][:50]
            }
            summaries.append(summary)
        except Exception:
            # Skip files that are corrupted or have malformed headers
            # rather than crashing the whole list operation
            continue

    return summaries


def delete_note(title):
    """
    Deletes the .md file for the given title.
    Returns True if deleted, False if the file didn't exist.
    """
    notes_dir = get_notes_dir()
    file_path = notes_dir / title_to_filename(title)

    if file_path.exists():
        file_path.unlink()
        return True
    return False