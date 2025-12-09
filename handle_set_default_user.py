from utils import load_config, save_config

def handle_set_default_user(user_name):
    """Sets the default user profile in the config."""
    config = load_config()
    user_profiles = config.get("user_profiles", {})

    if user_name not in user_profiles:
        print(f"Warning: '{user_name}' is not a configured user profile. It will still be set as default.")

    config["default_user"] = user_name
    save_config(config)
    print(f"Default user set to '{user_name}'.")

