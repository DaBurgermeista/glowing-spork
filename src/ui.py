# src/ui.py
from rich import print
from rich.table import Table

def display_menu(menu_options: dict) -> None:
    print()  # Blank line for breathing room
    for key, (label, _) in menu_options.items():
        print(f"[bold cyan]{key}[/bold cyan] -- {label}")

def view_list(data: list[dict]) -> None:
    if not data:
        print("[yellow]Your list is empty.[/yellow]")
        return

    table = Table(title="Material Tracker")
    table.add_column("Item", style="cyan")
    table.add_column("Have", justify="right", style="green")
    table.add_column("Need", justify="right", style="magenta")
    table.add_column("Remaining", justify="right", style="bold")

    for entry in data:
        remaining = max(0, entry["need"] - entry["have"])
        table.add_row(
            entry["name"],
            str(entry["have"]),
            str(entry["need"]),
            str(remaining),
        )

    print(table)

def add_update(data: list[dict]) -> bool:
    name = input("Item name: ").strip()
    if not name:
        print("[red]Item name cannot be empty.[/red]")
        return False

    try:
        have = int(input("Amount you have: "))
        need = int(input("Amount you need: "))
    except ValueError:
        print("[red]Please enter valid whole numbers.[/red]")
        return False

    for entry in data:
        if entry["name"].lower() == name.lower():
            entry["have"] = have
            entry["need"] = need
            print(f"[green]Updated {entry['name']}![/green]")
            return True

    data.append({"name": name, "have": have, "need": need})
    print(f"[green]Added {name}![/green]")
    return True