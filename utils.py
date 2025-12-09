import os
import json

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
    dest = config.get("dest", "commands")
    return os.path.join(path, dest, f"{shortcut_name}.bat")

def resolve_user_profile(user_profile):
    """Resolve the user profile name to the actual profile directory from config."""
    config = load_config()
    user_profiles = config.get("user_profiles", {})
    return user_profiles.get(user_profile, user_profile)

def create_or_update_shortcut(file_path, command, append_override):
    """Create or update a shortcut file with UTF-8 encoding."""
    import sys
    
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

