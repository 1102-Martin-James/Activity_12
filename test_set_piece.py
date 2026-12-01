import unittest
from board import Board
from player import Player

class TestUserInput(unittest.TestCase):


    def test_piece(self):
        board = Board()
        player_1 = Player()
        player_1.piece = "X"
        board.set_piece(1, 2, player_1)
        assert board.grid[1][2] == ' X '


if __name__ == '__main__':
    unittest.main()