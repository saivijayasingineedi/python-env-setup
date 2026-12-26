import sys
from colorama import Fore, init

def main():
    init(autoreset=True)
    name = input("Enter your name: ").strip() or "Student"
    print(Fore.GREEN + f"Hello, {name}! Your Python environment is ready.")
    print(f"Python version: {sys.version.split()[0]}")

if __name__ == "__main__":
    main()