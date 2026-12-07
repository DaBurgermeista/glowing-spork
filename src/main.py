# src/main.py
from rich import print
from rich.table import Table

test_entry = {
    "name": "Iron Ore",
    "have": 12,
    "need": 50,
}

data = [test_entry]

def view_list():
    if not data:
        print("[yellow]There are no enties yet...[/yellow]")
        return

    table = Table(title="List Tracker")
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
            str(remaining)
        )

    print(table)
    
    

def add_update():
    print("[yellow]Adding or updating...[/yellow]")

# Maps input key -> (Display Label, Function to run)
MENU_OPTIONS = {
    "1": ("View list", view_list),
    "2": ("Add/Update", add_update),
    "3": ("Quit", None),
}

def main_menu():
    while True:
        # _ is a throwaway since we don't use it and only want the label, but still want to unpack the tuple in MENU_OPTIONS
        for key, (label, _) in MENU_OPTIONS.items():
            print(f"[bold cyan]{key}[/bold cyan] -- {label}")

        choice = input(">> ").strip().lower()

        if choice in ("3", "q"):
            break
        elif choice in MENU_OPTIONS:
            _, action = MENU_OPTIONS[choice]
            action()
        else:
            print("[red]Invalid choice, try again.[/red]")


def main():
    main_menu()

if __name__ == "__main__":
    main()