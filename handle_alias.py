import os
import sys
from utils import get_file_path

def handle_alias(new_name, existing_name):
    existing_file = get_file_path(existing_name)
    new_file = get_file_path(new_name)

    if not os.path.exists(existing_file):
        print(f"Error: The shortcut '{existing_name}' does not exist.")
        input("Press Enter to continue...")
        sys.exit(1)

    with open(existing_file, "r", encoding="utf-8") as source:
        content = source.read()

    with open(new_file, "w", encoding="utf-8") as target:
        target.write(content)

