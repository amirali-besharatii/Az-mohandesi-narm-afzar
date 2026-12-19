import importlib.util
import pathlib
import sys
import unittest

MODULE_PATH = pathlib.Path(__file__).parents[1] / "src" / "password_tool.py"
SPEC = importlib.util.spec_from_file_location("exercise_04_password_tool", MODULE_PATH)
password_tool = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = password_tool
SPEC.loader.exec_module(password_tool)


class PasswordCheckerTests(unittest.TestCase):
    def test_password_with_all_required_conditions_is_strong(self):
        report = password_tool.check_password("G7!mQ2#v")
        self.assertEqual(report["score"], 5)
        self.assertEqual(report["label"], "strong")
        self.assertFalse(report["suggestions"])

    def test_exactly_eight_characters_can_pass(self):
        report = password_tool.check_password("Abcdef1!")
        self.assertTrue(report["checks"]["at_least_8_characters"])
        self.assertEqual(report["label"], "strong")

    def test_seven_characters_is_weak(self):
        report = password_tool.check_password("Abcde1!")
        self.assertFalse(report["checks"]["at_least_8_characters"])
        self.assertIn("at_least_8_characters", report["suggestions"])
        self.assertEqual(report["label"], "weak")

    def test_missing_character_groups_are_reported_and_weak(self):
        report = password_tool.check_password("abcdefghijkl")
        self.assertFalse(report["checks"]["uppercase"])
        self.assertFalse(report["checks"]["digit"])
        self.assertFalse(report["checks"]["special_character"])
        self.assertEqual(report["label"], "weak")

    def test_common_password_is_weak(self):
        report = password_tool.check_password("Password123")
        self.assertTrue(report["is_common"])
        self.assertEqual(report["label"], "weak")

    def test_generator_meets_all_requirements(self):
        password = password_tool.generate_password(8)
        self.assertEqual(len(password), 8)
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertTrue(any(c in password_tool.CHARACTER_GROUPS[3] for c in password))

    def test_generator_supports_selected_groups(self):
        password = password_tool.generate_password(
            12, use_lower=False, use_upper=True, use_digits=True, use_special=False
        )
        self.assertEqual(len(password), 12)
        self.assertTrue(all(c.isupper() or c.isdigit() for c in password))

    def test_generator_rejects_empty_groups(self):
        with self.assertRaises(ValueError):
            password_tool.generate_password(12, False, False, False, False)

    def test_generator_rejects_length_below_eight(self):
        with self.assertRaises(ValueError):
            password_tool.generate_password(7)


if __name__ == "__main__":
    unittest.main()
