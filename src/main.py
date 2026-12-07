# src/main.py
from rich import print
import storage
import ui

MENU_OPTIONS = {
    "1": ("View list", ui.view_list),
    "2": ("Add/Update", ui.add_update),
    "3": ("Quit", None),
}

def main_menu() -> None:
    data = storage.load_data()

    while True:
        ui.display_menu(MENU_OPTIONS)
        choice = input(">> ").strip().lower()

        if choice in ("3", "q"):
            print("[cyan]Goodbye![/cyan]")
            break
        elif choice in MENU_OPTIONS:
            _, action = MENU_OPTIONS[choice]
            changed = action(data)
            if changed:
                storage.save_data(data)
        else:
            print("[red]Invalid choice, try again.[/red]")

if __name__ == "__main__":
    main_menu()