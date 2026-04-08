from rich.console import Console
from rich.table import Table
import re

console = Console()


def render_note(note):
    """
    Displays a single note in the terminal with basic Markdown formatting.
    Handles these patterns line by line:
      - '# Heading'    → bold yellow heading
      - '## Heading'   → bold magenta subheading
      - '- item'       → green bullet point
      - '* item'       → green bullet point
      - '**text**'     → bold white text (inline)
      - plain text     → printed as-is
    """
    console.print(f"\n[bold blue]{note['title']}[/bold blue]")
    console.print(
        f"[dim]Created: {note['created_at']} | Updated: {note['updated_at']}[/dim]"
    )
    console.print("-" * 50)

    for line in note["content"].split("\n"):
        stripped = line.strip()

        # H1 heading: lines starting with a single #
        if stripped.startswith("# "):
            console.print(f"[bold yellow]{stripped[2:]}[/bold yellow]")

        # H2 heading: lines starting with ##
        elif stripped.startswith("## "):
            console.print(f"[bold magenta]{stripped[3:]}[/bold magenta]")

        # Bullet points: lines starting with - or *
        elif stripped.startswith("- ") or stripped.startswith("* "):
            console.print(f"[green]  • {stripped[2:]}[/green]")

        # ✅ FIX 6: Added **bold** inline rendering — was in the step-by-step
        #    plan but missing entirely from the original renderer.
        #    Replaces **text** patterns with [bold white]text[/bold white]
        #    using regex so multiple bold spans on one line all get converted.
        elif "**" in stripped:
            formatted = re.sub(r'\*\*(.+?)\*\*', r'[bold white]\1[/bold white]', line)
            console.print(formatted)

        # Plain text — print as-is including any leading whitespace
        else:
            console.print(line)

    console.print()


def render_note_list(notes):
    """
    Displays a formatted table of note summaries using rich.
    Shows title, a short preview of the content, and last modified date.
    Prints a friendly message if no notes are found.
    """
    if not notes:
        console.print("[yellow]No notes found. Create one to get started![/yellow]")
        return

    table = Table(title="Your Notes")
    table.add_column("Title",         style="bold blue")
    table.add_column("Preview",       style="white")
    table.add_column("Last Modified", style="dim")

    for note in notes:
        table.add_row(
            note["title"],
            note["preview"],
            note["updated_at"]
        )

    console.print(table)