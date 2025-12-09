import os
from utils import get_file_path, load_config

def handle_clip(shortcut_name, data):
    file_path = get_file_path(shortcut_name)
    config = load_config()
    base_path = config.get("path")
    command = f'python {os.path.join(base_path, "modules", "clipboarder", "main.py")} {data}'
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(command)

