import subprocess
from utils import load_config, get_file_path, resolve_user_profile, create_or_update_shortcut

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

    # Escape % characters for .bat files (%% is needed for literal %)
    escaped_url = url.replace('%', '%%')

    new_window_flag = "--new-window" if new_window else ""

    if user_profile:
        resolved_profile = resolve_user_profile(user_profile)
        command = f'start chrome {new_window_flag} --profile-directory="{resolved_profile}" "{escaped_url}"'
    else:
        command = f'start chrome {new_window_flag} "{escaped_url}"'

    create_or_update_shortcut(file_path, command, append_override)

    if should_open:
        subprocess.run(["cmd", "/c", file_path], shell=True)

