import importlib.util
import pathlib
import sys
import unittest

MODULE_PATH = pathlib.Path(__file__).parents[1] / "exercises" / "exercise-03-snake-terminal" / "main.py"
SPEC = importlib.util.spec_from_file_location("exercise_03_snake", MODULE_PATH)
snake_game = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = snake_game
SPEC.loader.exec_module(snake_game)


class SnakeLogicTests(unittest.TestCase):
    def test_initial_snake_has_three_segments(self):
        self.assertEqual(len(snake_game.initial_snake()), 3)

    def test_normal_move_keeps_length(self):
        moved, ate, hit = snake_game.advance_snake([(5, 5), (4, 5), (3, 5)], (1, 0), (10, 10))
        self.assertEqual(moved, [(6, 5), (5, 5), (4, 5)])
        self.assertFalse(ate)
        self.assertFalse(hit)

    def test_eating_increases_length(self):
        moved, ate, hit = snake_game.advance_snake([(5, 5), (4, 5), (3, 5)], (1, 0), (6, 5))
        self.assertEqual(len(moved), 4)
        self.assertTrue(ate)
        self.assertFalse(hit)

    def test_wall_collision(self):
        moved, ate, hit = snake_game.advance_snake([(23, 5), (22, 5), (21, 5)], (1, 0), None)
        self.assertTrue(hit)
        self.assertFalse(ate)
        self.assertEqual(len(moved), 3)

    def test_body_collision(self):
        _, _, hit = snake_game.advance_snake([(5, 5), (5, 6), (4, 6), (4, 5), (3, 5)], (-1, 0), None)
        self.assertTrue(hit)

    def test_moving_into_vacated_tail_is_allowed(self):
        _, _, hit = snake_game.advance_snake([(2, 2), (2, 3), (1, 3), (1, 2)], (-1, 0), None)
        self.assertFalse(hit)

    def test_opposite_direction(self):
        self.assertTrue(snake_game.opposite((1, 0), (-1, 0)))
        self.assertFalse(snake_game.opposite((1, 0), (0, -1)))

    def test_render_contains_score_and_symbols(self):
        board = snake_game.render([(2, 2), (1, 2)], (4, 4), 20, 6, 6)
        self.assertIn("Score: 20", board)
        self.assertIn("@", board)
        self.assertIn("*", board)


if __name__ == "__main__":
    unittest.main()
