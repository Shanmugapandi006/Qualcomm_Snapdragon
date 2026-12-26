"""Simple tests for basic concepts represented in the Week 1 project."""

import unittest

class ProjectBasicsTests(unittest.TestCase):
    def test_file_extension_examples(self):
        self.assertTrue("sample.py".endswith(".py"))
        self.assertTrue("notes.md".endswith(".md"))

    def test_ram_is_temporary_concept(self):
        # Concept check: RAM is working memory, distinct from persistent storage.
        ram_role = "temporary working memory"
        self.assertIn("temporary", ram_role)

    def test_safe_local_command_list(self):
        commands = ["Get-Location", "Get-ChildItem", "Get-Content"]
        self.assertEqual(len(commands), 3)
        self.assertTrue(all(command for command in commands))

if __name__ == "__main__":
    unittest.main()
