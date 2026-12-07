# src/main.py

MenuItems = {
    "Item 1",
    "Item 2",
    "Item 3",
}

from rich import print
def main_menu():
    for index, item in enumerate(MenuItems):
        print(f"{index} -- {item}")


def main():
    main_menu()

if __name__ == "__main__":
    main()