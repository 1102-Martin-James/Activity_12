from board import Board
from player import Player

def main():
   ##get player names
    player_1 = Player()
    player_1.name = input("Enter player 1 name: ")
    player_2 = Player()
    player_2.name = input("Enter player 2 name: ")

    player_1.piece = "X"
    player_2.piece = "O"

    board = Board()

    game_on = True
    current_player = player_1

    move_count = 0
    while game_on:
        board.display_board()
        print(f"{current_player.name}'s turn")
        board_row = board.get_user_row()
        board_col = board.get_user_col()
        board.set_piece(board_row, board_col, current_player)

        if board.check_win():
            print(f"{current_player.name} WINS!!!")
            game_on = False

        if board.check_draw(move_count):
            print("Lets call it a draw!")
            game_on = False
            
        if current_player == player_1:
            current_player = player_2
        else:
            current_player = player_1
    
        move_count += 1


if __name__ == "__main__":
    main()
