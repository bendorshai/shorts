import subprocess
from utils import get_file_path, create_or_update_shortcut

def handle_folder(shortcut_name, folder_path, append_override, should_open):
    file_path = get_file_path(shortcut_name)
    command = f'start explorer "{folder_path}"'
    create_or_update_shortcut(file_path, command, append_override)

    if should_open:
        subprocess.run(["cmd", "/c", file_path], shell=True)

