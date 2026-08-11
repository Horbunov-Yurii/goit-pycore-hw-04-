import sys
from pathlib import Path

from colorama import Fore, Style


def show_directory(path, prefix=""):
    
    print(Fore.BLUE + prefix + "📦 " + path.name + Style.RESET_ALL)

    items = list(path.iterdir())

    for index, item in enumerate(items):

        if index == len(items) - 1:
            branch = "└── "
            new_prefix = prefix + "    "
        else:
            branch = "├── "
            new_prefix = prefix + "│   "

        if item.is_dir():
            print(
                Fore.BLUE
                + prefix
                + branch
                + "📂 "
                + item.name
                + Style.RESET_ALL
            )

            show_directory(item, new_prefix)

        else:
            print(
                Fore.GREEN
                + prefix
                + branch
                + "📜 "
                + item.name
                + Style.RESET_ALL
            )


if len(sys.argv) < 2:
    print("Вкажіть шлях до директорії")
    sys.exit()

path = Path(sys.argv[1])

if not path.exists():
    print("Шлях не існує")
    sys.exit()

if not path.is_dir():
    print("Вказаний шлях не є директорією")
    sys.exit()

show_directory(path)

