from storage import save_note, note_exists, load_note, delete_note, list_notes
from datetime import datetime


def create_note(title, content):
    """
    Creates a new note with the given title and content.
    Returns (True, success_message) or (False, error_message).
    Validates that the title is not blank and doesn't already exist.
    """
    if not title.strip():
        return False, "Error: Title cannot be blank."

    if note_exists(title):
        return False, f"Error: A note titled '{title}' already exists."

    save_note(title, content)
    return True, f"Note '{title}' created successfully."


def update_note(title, new_content):
    """
    Updates the content of an existing note.
    Preserves the original created_at timestamp — only updated_at changes.
    Returns (True, success_message) or (False, error_message).
    """
    if not note_exists(title):
        return False, f"Error: Note '{title}' does not exist."

    # Load existing note to preserve its original created_at
    note = load_note(title)
    created_at = note["created_at"]
    updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    save_note(title, new_content, created_at=created_at, updated_at=updated_at)
    return True, f"Note '{title}' updated successfully."


def rename_note(old_title, new_title):
    """
    Renames a note by saving it under the new title and deleting the old file.
    Preserves both created_at and updated_at from the original.
    Checks that the old title exists and the new title doesn't already exist.
    Returns (True, success_message) or (False, error_message).
    """
    if not old_title.strip() or not new_title.strip():
        return False, "Error: Title cannot be blank."

    if not note_exists(old_title):
        return False, f"Error: Note '{old_title}' does not exist."

    if note_exists(new_title):
        return False, f"Error: A note titled '{new_title}' already exists."

    note = load_note(old_title)
    save_note(new_title, note["content"],
              created_at=note["created_at"],
              updated_at=note["updated_at"])
    delete_note(old_title)

    return True, f"Note '{old_title}' renamed to '{new_title}' successfully."


def get_note(title):
    """
    Returns a note dictionary by title, or None if it doesn't exist.
    Keys: title, created_at, updated_at, content.
    """
    if not note_exists(title):
        return None
    return load_note(title)


def get_all_notes():
    """
    Returns a summary list of all notes in the notes/ folder.
    Each entry has: title, created_at, updated_at, preview (first 50 chars).
    """
    return list_notes()


def search_notes(keyword):
    """
    Searches all notes for a keyword in either the title or content.
    Case-insensitive. Returns a list of matching note summaries.
    An empty keyword is rejected — it would match every note which is unhelpful.
    """
    if not keyword.strip():
        return []

    keyword = keyword.lower()
    results = []

    for note_summary in list_notes():
        # Load full note to search inside content too, not just the preview
        note = load_note(note_summary["title"])
        if keyword in note["title"].lower() or keyword in note["content"].lower():
            results.append(note_summary)

    return results