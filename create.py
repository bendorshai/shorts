import sys

from handle_url import handle_url
from handle_folder import handle_folder
from handle_clip import handle_clip
from handle_union import handle_union
from handle_alias import handle_alias
from handle_delete import handle_delete
from handle_remove_url import handle_remove_url
from handle_show_users import handle_show_users
from handle_set_user import handle_set_user
from handle_set_default_user import handle_set_default_user

def main():
    if len(sys.argv) < 2:
        print("Usage: script.py [url|folder|clip|union|alias|delete|remove-url|show-users|set-user|set-default-user] args...")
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

    elif operation in ["remove-url", "הסר-קישור"]:
        if len(args) < 3:
            print("Usage: script.py remove-url [shortcut_name] [index]")
            sys.exit(1)
        try:
            index = int(args[2])
            if index < 1:
                print("Error: Index must be a positive integer (1-based).")
                sys.exit(1)
            handle_remove_url(args[1], index, should_open)
        except ValueError:
            print("Error: Index must be a valid integer.")
            sys.exit(1)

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
        print("Invalid operation. Use one of: url, folder, clip, union, alias, delete, remove-url, show-users, set-user, set-default-user.")
        sys.exit(1)

    print("")
    input("hanging...") if should_hang else None

if __name__ == "__main__":
    main()
