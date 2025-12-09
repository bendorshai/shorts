from utils import load_config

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

