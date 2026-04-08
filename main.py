from rich.console import Console
from notes import (
    create_note, get_all_notes, get_note,
    update_note, rename_note,
    delete_note, search_notes
)
from renderer import render_note, render_note_list

console = Console()


def collect_multiline_input():
    """
    Collects multiple lines of text from the user until they type 'DONE'.
    Returns the full content as a single string with newlines.
    Used for both creating and editing notes.
    """
    console.print("[dim]Type your content. Enter 'DONE' on a new line when finished.[/dim]")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "DONE":
            break
        lines.append(line)
    return "\n".join(lines)


def main():
    while True:
        console.print("\n[bold cyan]=== Notes App ===[/bold cyan]")
        console.print("1. New Note")
        console.print("2. View All Notes")
        console.print("3. Open Note")
        console.print("4. Edit Note")
        console.print("5. Rename Note")
        console.print("6. Delete Note")
        console.print("7. Search Notes")
        console.print("8. Quit")

        choice = input("> ").strip()

        if choice == "8" or choice.lower() == "quit":
            console.print("[bold green]Goodbye![/bold green]")
            break

        if choice not in [str(i) for i in range(1, 9)]:
            console.print("[red]Invalid choice. Please enter a number from 1 to 8.[/red]")
            continue

        # ── 1. New Note ───────────────────────────────────────────────────────
        if choice == "1":
            # ✅ FIX 3: Validate title BEFORE entering the content loop.
            #    Original code jumped straight into multiline input even on
            #    a blank title, wasting the user's typing before failing.
            title = input("Enter note title: ").strip()
            if not title:
                console.print("[red]Title cannot be blank.[/red]")
                continue

            content = collect_multiline_input()
            success, message = create_note(title, content)

            if success:
                console.print(f"[green]{message}[/green]")
            else:
                console.print(f"[red]{message}[/red]")

        # ── 2. View All Notes ─────────────────────────────────────────────────
        elif choice == "2":
            # ✅ FIX 4: Removed leftover debug print "[yellow]View all notes selected[/yellow]"
            #    (and all similar lines throughout) — these were development
            #    placeholders that got left in by mistake.
            notes = get_all_notes()
            render_note_list(notes)

        # ── 3. Open Note ──────────────────────────────────────────────────────
        elif choice == "3":
            title = input("Enter the title of the note to open: ").strip()
            note = get_note(title)

            if note is None:
                console.print(f"[red]Note '{title}' not found.[/red]")
            else:
                render_note(note)

        # ── 4. Edit Note ──────────────────────────────────────────────────────
        elif choice == "4":
            title = input("Enter the title of the note to edit: ").strip()

            # ✅ FIX 2: Original code checked "if note is None" BEFORE ever
            #    calling get_note(title), so `note` was undefined — an instant
            #    NameError crash every time option 4 was chosen.
            note = get_note(title)
            if note is None:
                console.print(f"[red]Note '{title}' not found.[/red]")
                continue

            console.print("[dim]Current content:[/dim]")
            render_note(note)

            console.print("[dim]Enter the new content below.[/dim]")
            new_content = collect_multiline_input()
            success, message = update_note(title, new_content)

            if success:
                console.print(f"[green]{message}[/green]")
            else:
                console.print(f"[red]{message}[/red]")

        # ── 5. Rename Note ────────────────────────────────────────────────────
        elif choice == "5":
            old_title = input("Enter the current title of the note: ").strip()
            new_title = input("Enter the new title: ").strip()

            success, message = rename_note(old_title, new_title)

            if success:
                console.print(f"[green]{message}[/green]")
            else:
                console.print(f"[red]{message}[/red]")

        # ── 6. Delete Note ────────────────────────────────────────────────────
        elif choice == "6":
            title = input("Enter the title of the note to delete: ").strip()
            if not title:
                console.print("[red]Title cannot be blank.[/red]")
                continue

            confirm = input(f"Are you sure you want to delete '{title}'? (y/n): ").strip().lower()
            if confirm != "y":
                console.print("[yellow]Deletion cancelled.[/yellow]")
                continue

            success = delete_note(title)
            if success:
                console.print(f"[green]Note '{title}' deleted successfully.[/green]")
            else:
                console.print(f"[red]Note '{title}' not found.[/red]")

        # ── 7. Search Notes ───────────────────────────────────────────────────
        elif choice == "7":
            keyword = input("Enter a keyword to search for: ").strip()

            # ✅ FIX 5: Blank keyword now caught here AND in search_notes().
            #    Original code passed "" to search_notes where "" in any string
            #    is always True — so every single note would be returned,
            #    which is confusing and not useful behaviour.
            if not keyword:
                console.print("[red]Please enter a keyword to search for.[/red]")
                continue

            results = search_notes(keyword)

            if results:
                render_note_list(results)
            else:
                console.print(f"[yellow]No notes found containing '{keyword}'.[/yellow]")
                console.print("[dim]Try a different keyword or check your spelling.[/dim]")


if __name__ == "__main__":
    main()