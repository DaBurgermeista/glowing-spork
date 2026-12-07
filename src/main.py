# src/main.py
from rich import print

def view_list():
    print("[green]Viewing list...[/green]")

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