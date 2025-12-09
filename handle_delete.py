import os
import sys
from utils import get_file_path

def handle_delete(shortcut_name):
    file_path = get_file_path(shortcut_name)
    if os.path.exists(file_path):
        os.remove(file_path)
        print(f"Shortcut '{shortcut_name}' has been deleted.")
    else:
        print(f"Error: The shortcut '{shortcut_name}' does not exist.")
        input("Press Enter to continue...")
        sys.exit(1)

