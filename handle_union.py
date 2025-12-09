from utils import get_file_path

def handle_union(new_command_name, commands):
    file_path = get_file_path(new_command_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("chcp 65001 >nul\n")  # Ensure UTF-8 encoding in batch file
        for command in commands:
            f.write(f'start {command}\n')

