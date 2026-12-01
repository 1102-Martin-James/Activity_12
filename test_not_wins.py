import unittest
from board import Board

class TestUserInput(unittest.TestCase):


    def test_check_not_wins(self):
        board = Board()
        board.grid[0][0] = ' O '
        board.grid[0][1] = ' X '
        board.grid[0][2] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][0] = ' X '
        board.grid[0][1] = ' O '
        board.grid[0][2] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[1][0] = ' X '
        board.grid[1][1] = ' O '
        board.grid[1][2] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[1][0] = ' O '
        board.grid[1][1] = ' X '
        board.grid[1][2] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[2][0] = ' X '
        board.grid[2][1] = ' X '
        board.grid[2][2] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[2][0] = ' O '
        board.grid[2][1] = ' O '
        board.grid[2][2] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][0] = ' X '
        board.grid[1][0] = ' O '
        board.grid[2][0] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][0] = ' O '
        board.grid[1][0] = ' X '
        board.grid[2][0] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][1] = ' X ' 
        board.grid[1][1] = ' X '
        board.grid[2][1] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][1] = ' O ' 
        board.grid[1][1] = ' O '
        board.grid[2][1] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][2] = ' O '
        board.grid[1][2] = ' X '
        board.grid[2][2] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][2] = ' X '
        board.grid[1][2] = ' O '
        board.grid[2][2] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][0] = ' X '
        board.grid[1][1] = ' O '
        board.grid[2][2] = ' X '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][0] = ' O '
        board.grid[1][1] = ' X '
        board.grid[2][2] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][2] = ' X '
        board.grid[1][1] = ' X '
        board.grid[2][0] = ' O '
        self.assertFalse(board.check_win())

        board = Board()
        board.grid[0][2] = ' O '
        board.grid[1][1] = ' O '
        board.grid[2][0] = ' X '
        self.assertFalse(board.check_win())


if __name__ == '__main__':
    unittest.main()
        