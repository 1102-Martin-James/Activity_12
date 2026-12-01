import unittest
from board import Board

class TestUserInput(unittest.TestCase):


    def test_draw(self):
        board = Board()
        self.assertFalse(board.check_draw(0))

        board = Board()
        self.assertFalse(board.check_draw(1))

        board = Board()
        self.assertFalse(board.check_draw(2))

        board = Board()
        self.assertFalse(board.check_draw(3))

        board = Board()
        self.assertFalse(board.check_draw(4))

        board = Board()
        self.assertFalse(board.check_draw(5))

        board = Board()
        self.assertFalse(board.check_draw(6))

        board = Board()
        self.assertFalse(board.check_draw(7))

        board = Board()
        self.assertFalse(board.check_draw(8))

        board = Board()
        self.assertTrue(board.check_draw(9))

if __name__ == '__main__':
    unittest.main()