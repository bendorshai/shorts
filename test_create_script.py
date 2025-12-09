import os
import subprocess
import unittest
import json

def load_shortcuts_dir():
    """Load the shortcuts directory from config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file '{config_path}' not found.")
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)
    return config.get("path", "c:\\shorts")

class CreateScriptTestCase(unittest.TestCase):
    """
    Test case for the create.py script.
    This suite ensures that commands generate the correct .bat files
    and that cleanup happens after each test.
    """

    @classmethod
    def setUpClass(cls):
        """Ensure the shortcuts directory exists."""
        cls.SHORTCUTS_DIR = load_shortcuts_dir()
        os.makedirs(cls.SHORTCUTS_DIR, exist_ok=True)

    def setUp(self):
        """Clean up before each test."""
        for filename in os.listdir(self.SHORTCUTS_DIR):
            if filename.startswith("testcase_"):
                os.remove(os.path.join(self.SHORTCUTS_DIR, filename))

    def run_create_command(self, args):
        """Runs the create.py command and returns the result."""
        result = subprocess.run(["python", "create.py"] + args, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Test failed when running command: {args}\nError: {result.stderr}")
        return result

    def get_bat_content(self, shortcut_name):
        """Reads the .bat file content."""
        file_path = os.path.join(self.SHORTCUTS_DIR, f"{shortcut_name}.bat")
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def delete_shortcut(self, shortcut_name):
        """Deletes the created .bat file."""
        subprocess.run(["python", "create.py", "delete", shortcut_name])

    def test_url_append_override(self):
        """Test creating a URL shortcut with --append and --override."""
        shortcut_name = "testcase_append_override"
        url1 = "https://example1.com"
        url2 = "https://example2.com"

        # Create initial shortcut
        result = self.run_create_command(["url", shortcut_name, url1])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Append another URL
        result = self.run_create_command(["url", shortcut_name, url2, "--append"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        content = self.get_bat_content(shortcut_name)
        self.assertIn(url1, content)
        self.assertIn(url2, content)

        # Override with a single URL
        result = self.run_create_command(["url", shortcut_name, url1, "--override"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        content = self.get_bat_content(shortcut_name)
        self.assertIn(url1, content)
        self.assertNotIn(url2, content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_url_no_user(self):
        """Test creating a URL shortcut with --no-user argument."""
        shortcut_name = "testcase_no_user_argument"
        url = "https://no-user-example.com"

        # Run the create command without user profile
        result = self.run_create_command(["url", shortcut_name, url, "--no-user"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        content = self.get_bat_content(shortcut_name)

        self.assertNotIn("--profile-directory", content)
        self.assertIn(url, content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_url_default_user(self):
        """Test using the default user for URL creation."""
        shortcut_name = "testcase_default_user"
        url = "https://default-user-example.com"

        # Set up default user in config
        result = self.run_create_command(["set-user", "test_default", "Profile Default"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        self.run_create_command(["set-default-user", "test_default"])

        # Run the create command without specifying a user
        result = self.run_create_command(["url", shortcut_name, url])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        content = self.get_bat_content(shortcut_name)

        self.assertIn("--profile-directory=\"Profile Default\"", content)
        self.assertIn(url, content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_url_explicit_user(self):
        """Test specifying a user explicitly overrides the default user."""
        shortcut_name = "testcase_explicit_user"
        url = "https://explicit-user-example.com"

        # Set up default user and explicit user
        self.run_create_command(["set-user", "test_default", "Profile Default"])
        self.run_create_command(["set-user", "test_explicit", "Profile Explicit"])
        result = self.run_create_command(["set-default-user", "test_default"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Run the create command with an explicit user
        result = self.run_create_command(["url", shortcut_name, url, "--user=test_explicit"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        content = self.get_bat_content(shortcut_name)

        self.assertIn("--profile-directory=\"Profile Explicit\"", content)
        self.assertNotIn("Profile Default", content)
        self.assertIn(url, content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_folder_creation(self):
        """Test creating a folder shortcut."""
        shortcut_name = "testcase_folder_shortcut"
        folder_path = "C:\\Users\\Public"

        # Run the create command
        result = self.run_create_command(["folder", shortcut_name, folder_path])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Read the .bat content
        content = self.get_bat_content(shortcut_name)

        self.assertIn(f"start explorer \"{folder_path}\"", content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_clip_command(self):
        """Test creating a clipboard shortcut."""
        shortcut_name = "testcase_clip_command"
        clipboard_text = "Hello, Clipboard!"

        # Run the create command
        result = self.run_create_command(["clip", shortcut_name, clipboard_text])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Read the .bat content
        content = self.get_bat_content(shortcut_name)

        self.assertIn(clipboard_text, content)
        self.assertIn("clipboarder", content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_union_command(self):
        """Test creating a union of commands."""
        shortcut_name = "testcase_union_command"
        commands = ["echo Hello", "echo World"]

        # Run the create command
        result = self.run_create_command(["union", shortcut_name] + commands)
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Read the .bat content
        content = self.get_bat_content(shortcut_name)

        self.assertIn("echo Hello", content)
        self.assertIn("echo World", content)

        # Cleanup
        self.delete_shortcut(shortcut_name)

    def test_alias_command(self):
        """Test creating an alias of an existing shortcut."""
        original_shortcut = "testcase_original_alias"
        alias_shortcut = "testcase_alias_command"

        # Create the original shortcut
        result = self.run_create_command(["url", original_shortcut, "https://example.com"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Create alias
        result = self.run_create_command(["alias", alias_shortcut, original_shortcut])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Read the .bat content for alias
        content = self.get_bat_content(alias_shortcut)

        self.assertIn("https://example.com", content)

        # Cleanup
        self.delete_shortcut(original_shortcut)
        self.delete_shortcut(alias_shortcut)

    def test_set_default_user(self):
        """Test setting the default user profile."""
        result = self.run_create_command(["set-user", "test_user", "Profile 1"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")
        result = self.run_create_command(["set-default-user", "test_user"])
        self.assertEqual(result.returncode, 0, f"Command failed: {result.stderr}")

        # Verify config.json default user was set
        config_path = os.path.join(os.path.dirname(__file__), "config.json")
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)

        self.assertEqual(config.get("default_user"), "test_user")

    def tearDown(self):
        """Clean up test shortcuts after each test."""
        for filename in os.listdir(self.SHORTCUTS_DIR):
            if filename.startswith("testcase_"):
                os.remove(os.path.join(self.SHORTCUTS_DIR, filename))

if __name__ == "__main__":
    unittest.main()
