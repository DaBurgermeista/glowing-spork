# src/main.py
from rich import print
def main_menu():
    print("[italic red]Hello[/italic red] World!", locals())

def main():
    main_menu()

if __name__ == "__main__":
    main()