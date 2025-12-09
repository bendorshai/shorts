import os
import sys
import re
import subprocess
from utils import get_file_path

def handle_remove_url(shortcut_name, index, should_open):
    """Remove a specific URL (by 1-based index) from a .bat file created by the url command."""
    file_path = get_file_path(shortcut_name)
    
    if not os.path.exists(file_path):
        print(f"Error: The shortcut '{shortcut_name}' does not exist.")
        input("Press Enter to continue...")
        sys.exit(1)
    
    # Read file content
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    # Find all lines matching "start chrome" commands using regex
    chrome_command_pattern = re.compile(r'^start chrome.*$')
    chrome_lines = []
    chrome_line_indices = []
    
    for i, line in enumerate(lines):
        if chrome_command_pattern.match(line.strip()):
            chrome_lines.append(line)
            chrome_line_indices.append(i)
    
    # Validation checks
    if len(chrome_lines) == 0:
        print("Warning: The .bat file does not contain any 'start chrome' commands.")
        input("Press Enter to continue...")
        sys.exit(1)
    
    if index > len(chrome_lines):
        print(f"Warning: Index {index} is out of bounds. The file contains only {len(chrome_lines)} URL(s).")
        input("Press Enter to continue...")
        sys.exit(1)
    
    if len(chrome_lines) == 1 and index == 1:
        print("Warning: The file contains only 1 URL. Please use the 'delete' command to remove the entire shortcut instead.")
        input("Press Enter to continue...")
        sys.exit(1)
    
    # Remove the line at the specified index (1-based, convert to 0-based)
    line_to_remove = chrome_line_indices[index - 1]
    lines.pop(line_to_remove)
    
    # Write file back
    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(lines)
    
    print(f"URL at index {index} has been removed from '{shortcut_name}'.")

    if should_open:
        subprocess.run(["cmd", "/c", file_path], shell=True)

