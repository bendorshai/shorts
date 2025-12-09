from utils import load_config, save_config

def handle_set_user(name, value):
    """Sets or updates a user profile in the config."""
    config = load_config()
    if "user_profiles" not in config:
        config["user_profiles"] = {}
    config["user_profiles"][name] = value
    save_config(config)
    print(f"User profile '{name}' set to '{value}'.")

