# src/main.py

MenuItems = {
    "View list",
    "Add/Update",
    "Quit",
}

from rich import print
def main_menu():
    while True:
        for index, item in enumerate(MenuItems, 1):
            print(f"{index} -- {item}")
        
        choice = input(">> ")
        if choice in ("3", "q"):
            break


def main():
    main_menu()

if __name__ == "__main__":
    main()