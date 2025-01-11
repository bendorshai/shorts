import os
import sys
import json
import subprocess

def load_config():
    """Load the configuration from config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file '{config_path}' not found.")
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_config(config):
    """Save the configuration to config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)

def get_file_path(shortcut_name):
    """Get the file path for the shortcut."""
    config = load_config()
    path = config.get("path", "c:\\shorts")
    return os.path.join(path, f"{shortcut_name}.bat")

def resolve_user_profile(user_profile):
    """Resolve the user profile name to the actual profile directory from config."""
    config = load_config()
    user_profiles = config.get("user_profiles", {})
    return user_profiles.get(user_profile, user_profile)

def create_or_update_shortcut(file_path, command, append_override):
    """Create or update a shortcut file with UTF-8 encoding."""
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("chcp 65001 >nul\n")  # Ensure UTF-8 encoding in batch file
            f.write(f"{command}\n")
            exit(0)

    if not append_override:
        print(f"The file '{file_path}' already exists. Append or Override? (a/o):")
        user_choice = input().strip().lower()
        if user_choice == "a":
            append_override = 'append'
        elif user_choice == "o":
            append_override = 'override'
        else:
            print("Invalid choice. Exiting.")
            sys.exit(1)

    if append_override == "append":
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"{command}\n")
    elif append_override == "override":
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("chcp 65001 >nul\n")  # Ensure UTF-8 encoding in batch file
            f.write(f"{command}\n")

def handle_url(shortcut_name, url, append_override, should_open, user_profile=None):
    file_path = get_file_path(shortcut_name)
    if user_profile:
        resolved_profile = resolve_user_profile(user_profile)
        command = f'start chrome --profile-directory="{resolved_profile}" "{url}"'
    else:
        command = f'start chrome "{url}"'
    create_or_update_shortcut(file_path, command, append_override)

    if should_open:
        subprocess.run(["cmd", "/c", file_path], shell=True)

def handle_folder(shortcut_name, folder_path, append_override, should_open):
    file_path = get_file_path(shortcut_name)
    command = f'start explorer "{folder_path}"'
    create_or_update_shortcut(file_path, command, append_override)

    if should_open:
        subprocess.run(["cmd", "/c", file_path], shell=True)

def handle_clip(shortcut_name, data):
    file_path = get_file_path(shortcut_name)
    command = f'node {os.path.join(os.path.dirname(file_path), "clipboarder", "index.js")} {data}'
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(command)

def handle_union(new_command_name, commands):
    file_path = get_file_path(new_command_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("chcp 65001 >nul\n")  # Ensure UTF-8 encoding in batch file
        for command in commands:
            f.write(f'start {command}\n')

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

def handle_remove(shortcut_name):
    file_path = get_file_path(shortcut_name)
    if os.path.exists(file_path):
        os.remove(file_path)
        print(f"Shortcut '{shortcut_name}' has been removed.")
    else:
        print(f"Error: The shortcut '{shortcut_name}' does not exist.")
        input("Press Enter to continue...")
        sys.exit(1)

def handle_show_users():
    """Prints the user profiles dictionary."""
    config = load_config()
    user_profiles = config.get("user_profiles", {})
    if not user_profiles:
        print("No user profiles configured.")
    else:
        print("User profiles:")
        for key, value in user_profiles.items():
            print(f"  {key}: {value}")

def handle_set_user(name, value):
    """Sets or updates a user profile in the config."""
    config = load_config()
    if "user_profiles" not in config:
        config["user_profiles"] = {}
    config["user_profiles"][name] = value
    save_config(config)
    print(f"User profile '{name}' set to '{value}'.")

def main():
    if len(sys.argv) < 2:
        print("Usage: script.py [url|folder|clip|union|alias|remove|show-users|set-user|קישור|תיקיה|שכפול|הסר] args...")
        sys.exit(1)

    operation = sys.argv[1]
    args = sys.argv[1:]

    should_open = "--open" in args or "--פתח" in args
    should_hang = "--hang" in args or "--חכה" in args
    append_override = ""

    if "--append" in args or "--הוסף" in args:
        append_override = "append"
    elif "--override" in args or "--דרוס" in args:
        append_override = "override"

    user_profile = None
    for arg in args:
        if arg.startswith("--user="):
            user_profile = arg.split("=", 1)[1].strip('"')

    if operation in ["url", "קישור"]:
        if len(args) < 3:
            print("Usage: script.py url [shortcut_name] [url] [--user=<profile_name>]")
            input("") if should_hang else None
            sys.exit(1)
        handle_url(args[1], args[2], append_override, should_open, user_profile)

    elif operation in ["folder", "תיקיה"]:
        if len(args) < 3:
            print("Usage: script.py folder [shortcut_name] [folder_path]")
            input("") if should_hang else None
            sys.exit(1)
        handle_folder(args[1], args[2], append_override, should_open)

    elif operation in ["clip", "קליפ"]:
        if len(args) < 3:
            print("Usage: script.py clip [shortcut_name] [data]")
            input("") if should_hang else None
            sys.exit(1)
        handle_clip(args[1], args[2])

    elif operation in ["union", "איחוד"]:
        if len(args) < 3:
            print("Usage: script.py union [new_command_name] [commands...]")
            input("") if should_hang else None
            sys.exit(1)
        handle_union(args[1], args[2:])

    elif operation in ["alias", "שכפול"]:
        if len(args) < 3:
            print("Usage: script.py alias [new_name] [existing_name]")
            input("") if should_hang else None
            sys.exit(1)
        handle_alias(args[1], args[2])

    elif operation in ["delete", "מחיקה"]:
        if len(args) < 2:
            print("Usage: script.py remove [shortcut_name]")
            input("") if should_hang else None
            sys.exit(1)
        handle_remove(args[1])

    elif operation == "show-users":
        handle_show_users()
        should_hang = True

    elif operation == "set-user":
        if len(args) < 3:
            print("Usage: script.py set-user [name] [value]")
            sys.exit(1)
        handle_set_user(args[1], args[2])
        should_hand = True

    else:
        print("Invalid operation. Use one of: url, folder, clip, union, alias, remove, show-users, set-user, קישור, תיקיה, שכפול, הסר.")
        input("") if should_hang else None
        sys.exit(1)

    print("")
    input("hanging...") if should_hang else None

if __name__ == "__main__":
    main()
