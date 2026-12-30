import unittest
import subprocess
import sys
import re
import string

from pathlib import Path


class TestPasswordIntegration(unittest.TestCase):

    # Helper function to run the password generator
    def run_program(self, inputs):

        script_path = Path(__file__).resolve().parent / "password_generator.py"

        result = subprocess.run(
            [sys.executable, str(script_path)],
            input="\n".join(inputs) + "\n",
            capture_output=True,
            text=True,
            timeout=5
        )

        self.assertEqual(
            result.returncode,
            0,
            msg=result.stderr
        )

        return result.stdout

    # Helper function to extract generated passwords
    def get_passwords(self, output):

        return re.findall(
            r"(?:New Generated Password|Regenerated Password|Generated Password): (.+)",
            output
        )

    # Test 1 - Random password generation
    def test_random_password(self):

        output = self.run_program([
            "1", "16", "3", "4", "2",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 1)

        password = passwords[0]

        self.assertEqual(len(password), 16)

        self.assertEqual(sum(c.isupper() for c in password), 3)

        self.assertEqual(sum(c.isdigit() for c in password), 4)

        self.assertEqual(sum(c in string.punctuation for c in password), 2)

        self.assertEqual(sum(c.islower() for c in password), 7)

    # Test 2 - Predefined themed password
    def test_themed_password(self):

        output = self.run_program([
            "2", "space", "20", "1",
            "2", "3", "2",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 1)

        self.assertEqual(len(passwords[0]), 20)

        self.assertIn("Selected words:", output)

        self.assertIn("Estimated Entropy:", output)

        self.assertIn("Estimated Strength:", output)

    # Test 3 - Custom theme
    def test_custom_theme(self):

        output = self.run_program([
            "2", "custom",
            "turbo, engine, racing, speed",
            "30", "3", "2", "2", "2",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords[0]), 30)

        self.assertIn("Selected words:", output)

    # Test 4 - Invalid main menu input
    def test_invalid_menu_input(self):

        output = self.run_program([
            "9", "hello", "3"
        ])

        self.assertIn("Enter a number between 1 and 3.", output)

        self.assertIn("Please enter a valid integer.", output)

    # Test 5 - Strengthening
    def test_strengthening(self):

        output = self.run_program([
            "1", "12", "2", "2", "2",
            "2", "20",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 2)

        self.assertEqual(len(passwords[0]), 12)

        self.assertEqual(len(passwords[1]), 20)

        self.assertTrue(passwords[1].startswith(passwords[0]))

    # Test 6 - Repeated strengthening
    def test_repeated_strengthening(self):

        output = self.run_program([
            "1", "12", "2", "2", "2",
            "2", "20",
            "2", "30",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 3)

        self.assertEqual(
            [len(password) for password in passwords],
            [12, 20, 30]
        )

    # Test 7 - Random password regeneration
    def test_random_regeneration(self):

        output = self.run_program([
            "1", "16", "3", "4", "2",
            "3",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 2)

        for password in passwords:

            self.assertEqual(len(password), 16)

            self.assertEqual(sum(c.isupper() for c in password), 3)

            self.assertEqual(sum(c.isdigit() for c in password), 4)

            self.assertEqual(sum(c in string.punctuation for c in password), 2)

    # Test 8 - Themed password regeneration
    def test_themed_regeneration(self):

        output = self.run_program([
            "2", "space", "20", "2",
            "2", "2", "2",
            "3",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 2)

        self.assertEqual(len(passwords[0]), 20)

        self.assertEqual(len(passwords[1]), 20)

    # Test 9 - Regeneration after strengthening
    def test_strengthened_regeneration(self):

        output = self.run_program([
            "1", "16", "3", "4", "2",
            "2", "24",
            "3",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(
            [len(password) for password in passwords],
            [16, 24, 24]
        )

    # Test 10 - Maximum password length
    def test_maximum_password_length(self):

        output = self.run_program([
            "1", "128", "32", "32", "32",
            "2",
            "3",
            "1", "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(len(passwords), 2)

        self.assertEqual(len(passwords[0]), 128)

        self.assertEqual(len(passwords[1]), 128)

        self.assertIn("Maximum password length reached.", output)

    # Test 11 - Generate multiple passwords in one session
    def test_multiple_password_sessions(self):

        output = self.run_program([
            "1", "10", "0", "0", "0",
            "1",
            "1", "16", "3", "4", "2",
            "1",
            "3"
        ])

        passwords = self.get_passwords(output)

        self.assertEqual(
            [len(password) for password in passwords],
            [10, 16]
        )

    # Test 12 - Exit through password options
    def test_exit_password_menu(self):

        output = self.run_program([
            "1", "10", "0", "0", "0",
            "4"
        ])

        self.assertIn(
            "Thank you for using the Password Generator!",
            output
        )

    # Test 13 - Exit through main menu
    def test_exit_main_menu(self):

        output = self.run_program(["3"])

        self.assertIn(
            "Thank you for using the Password Generator!",
            output
        )


if __name__ == "__main__":
    unittest.main()
