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
        return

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

def handle_url(shortcut_name, url, append_override, should_open, user_profile=None, no_user=False, new_window=False):
    config = load_config()
    default_user = config.get("default_user")

    # Check for default user if no explicit user or --no-user is provided
    if not user_profile and not no_user and default_user:
        resolved_default_user = resolve_user_profile(default_user)
        if resolved_default_user == default_user:
            print(f"Warning: Default user '{default_user}' not found in user_profiles. Ignoring default.")
        else:
            user_profile = default_user

    file_path = get_file_path(shortcut_name)

    new_window_flag = "--new-window" if new_window else ""

    if user_profile:
        resolved_profile = resolve_user_profile(user_profile)
        command = f'start chrome {new_window_flag} --profile-directory="{resolved_profile}" "{url}"'
    else:
        command = f'start chrome {new_window_flag} "{url}"'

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
    command = f'python {os.path.join(os.path.dirname(file_path), "clipboarder", "main.py")} {data}'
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

def handle_delete(shortcut_name):
    file_path = get_file_path(shortcut_name)
    if os.path.exists(file_path):
        os.remove(file_path)
        print(f"Shortcut '{shortcut_name}' has been deleted.")
    else:
        print(f"Error: The shortcut '{shortcut_name}' does not exist.")
        input("Press Enter to continue...")
        sys.exit(1)

def handle_show_users():
    """Prints the user profiles dictionary, highlighting the default user."""
    config = load_config()
    user_profiles = config.get("user_profiles", {})
    default_user = config.get("default_user")

    if not user_profiles:
        print("No user profiles configured.")
    else:
        if default_user and default_user in user_profiles:
            print(f"Default User:\n  {default_user}: {user_profiles[default_user]}")
        elif default_user:
            print(f"Warning: Default user '{default_user}' not found in user_profiles.")

        print("User profiles:")
        for key, value in user_profiles.items():
            if key != default_user:
                print(f"  {key}: {value}")

def handle_set_user(name, value):
    """Sets or updates a user profile in the config."""
    config = load_config()
    if "user_profiles" not in config:
        config["user_profiles"] = {}
    config["user_profiles"][name] = value
    save_config(config)
    print(f"User profile '{name}' set to '{value}'.")

def handle_set_default_user(user_name):
    """Sets the default user profile in the config."""
    config = load_config()
    user_profiles = config.get("user_profiles", {})

    if user_name not in user_profiles:
        print(f"Warning: '{user_name}' is not a configured user profile. It will still be set as default.")

    config["default_user"] = user_name
    save_config(config)
    print(f"Default user set to '{user_name}'.")

def main():
    if len(sys.argv) < 2:
        print("Usage: script.py [url|folder|clip|union|alias|delete|show-users|set-user|set-default-user] args...")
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
    no_user = "--no-user" in args or "--בלי-יוזר" in args
    new_window = "--new" in args or "--חדש" in args

    for arg in args:
        if arg.startswith("--user=") or arg.startswith("--יוזר="):
            user_profile = arg.split("=", 1)[1].strip('"')

    if operation in ["url", "קישור", "לינק"]:
        if len(args) < 3:
            print("Usage: script.py url [shortcut_name] [url] [--user=<profile_name>] [--no-user] [--new]")
            sys.exit(1)
        handle_url(args[1], args[2], append_override, should_open, user_profile, no_user, new_window)

    elif operation in ["folder", "תיקייה"]:
        if len(args) < 3:
            print("Usage: script.py folder [shortcut_name] [folder_path]")
            sys.exit(1)
        handle_folder(args[1], args[2], append_override, should_open)

    elif operation in ["clip", "קליפ"]:
        if len(args) < 3:
            print("Usage: script.py clip [shortcut_name] [data]")
            sys.exit(1)
        handle_clip(args[1], args[2])

    elif operation in ["union", "איחוד"]:
        if len(args) < 3:
            print("Usage: script.py union [new_command_name] [commands...]")
            sys.exit(1)
        handle_union(args[1], args[2:])

    elif operation in ["alias", "שכפול"]:
        if len(args) < 3:
            print("Usage: script.py alias [new_name] [existing_name]")
            sys.exit(1)
        handle_alias(args[1], args[2])

    elif operation in ["delete", "מחק", "מחיקה"]:
        if len(args) < 2:
            print("Usage: script.py delete [shortcut_name]")
            sys.exit(1)
        handle_delete(args[1])

    elif operation in ["show-users", "הצג-יוזרים"]:
        handle_show_users()
        should_hang = True

    elif operation in ["set-user", "הגדר-יוזר"]:
        if len(args) < 3:
            print("Usage: script.py set-user [name] [value]")
            sys.exit(1)
        handle_set_user(args[1], args[2])

    elif operation in ["set-default-user", "הגדר-יוזר-דיפולטי"]:
        if len(args) < 2:
            print("Usage: script.py set-default-user [user_name]")
            sys.exit(1)
        handle_set_default_user(args[1])

    else:
        print("Invalid operation. Use one of: url, folder, clip, union, alias, delete, show-users, set-user, set-default-user.")
        sys.exit(1)

    print("")
    input("hanging...") if should_hang else None

if __name__ == "__main__":
    main()
