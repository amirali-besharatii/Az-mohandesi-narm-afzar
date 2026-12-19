import importlib.util
import pathlib
import sys
import unittest

MODULE_PATH = pathlib.Path(__file__).parents[1] / "src" / "number_guessing.py"
SPEC = importlib.util.spec_from_file_location("exercise_05_number_guessing", MODULE_PATH)
game = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = game
SPEC.loader.exec_module(game)


class NumberGuessingTests(unittest.TestCase):
    def test_difficulty_settings(self):
        self.assertEqual(game.difficulty_settings("1"), ("Asan", 1, 50, 10))
        self.assertEqual(game.difficulty_settings("2"), ("Motavaset", 1, 100, 8))
        self.assertEqual(game.difficulty_settings("3"), ("Sakht", 1, 200, 7))

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            game.difficulty_settings("4")

    def test_evaluate_guess(self):
        self.assertEqual(game.evaluate_guess(12, 12), "correct")
        self.assertEqual(game.evaluate_guess(12, 8), "low")
        self.assertEqual(game.evaluate_guess(12, 18), "high")

    def test_win_round(self):
        answers = iter(["1", "25"])
        output = []
        won = game.play_round(lambda prompt: next(answers), output.append, lambda low, high: 25)
        self.assertTrue(won)
        self.assertTrue(any("Afarin" in line for line in output))

    def test_loss_round_reveals_number(self):
        answers = iter(["1"] + ["1"] * 10)
        output = []
        won = game.play_round(lambda prompt: next(answers), output.append, lambda low, high: 25)
        self.assertFalse(won)
        self.assertTrue(any("25" in line for line in output))

    def test_invalid_and_out_of_range_guesses_are_reprompted(self):
        answers = iter(["1", "abc", "100", "25"])
        output = []
        won = game.play_round(lambda prompt: next(answers), output.append, lambda low, high: 25)
        self.assertTrue(won)
        self.assertTrue(any("adad-e sahih" in line for line in output))
        self.assertTrue(any("bayad beyn" in line for line in output))


if __name__ == "__main__":
    unittest.main()
