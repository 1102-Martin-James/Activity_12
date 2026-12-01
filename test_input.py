import unittest
from board import Board

class TestUserInput(unittest.TestCase):


    def test_valid_row(self):
        board = Board()
        self.assertFalse(board.valid_row("1"))

        board = Board()
        self.assertFalse(board.valid_row("2"))

        board = Board()
        self.assertFalse(board.valid_row("3"))

        board = Board()
        self.assertTrue(board.valid_row("6"))

        board = Board()
        self.assertTrue(board.valid_row("A"))

    def test_valid_col(self):
        board = Board()
        self.assertFalse(board.valid_col("A"))

        board = Board()
        self.assertFalse(board.valid_col("a"))

        board = Board()
        self.assertFalse(board.valid_col("B"))

        board = Board()
        self.assertFalse(board.valid_col("b"))

        board = Board()
        self.assertFalse(board.valid_col("C"))

        board = Board()
        self.assertFalse(board.valid_col("c"))

        board = Board()
        self.assertTrue(board.valid_col("6"))

        board = Board()
        self.assertTrue(board.valid_col("Z"))

if __name__ == '__main__':
    unittest.main()
        