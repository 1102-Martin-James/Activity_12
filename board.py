class Board:
    def __init__(self):
        # Initialize a 3x3 board with empty spaces
        self.grid = [[" " for _ in range(3)] for _ in range(3)]
        self.game_board = [
        ["    A ", "  B  ", "  C  "],
        [" 1 ", f" {self.grid[0][0]} ", "|", f" {self.grid[0][1]} ", "|", f" {self.grid[0][2]} "],
        ["   ", "---", "+", "---", "+", "---"],
        [" 2 ", f" {self.grid[1][0]} ", "|", f" {self.grid[1][1]} ", "|", f" {self.grid[1][2]} "],
        ["   ", "---", "+", "---", "+", "---"],
        [" 3 ", f" {self.grid[2][0]} ", "|", f" {self.grid[2][1]} ", "|", f" {self.grid[2][2]} "]
        ]
        
    def display_board(self):
      for row in self.game_board:
         print("".join(row))

    
    def check_win(self):
        win = False
        ##row 1 win
        if self.grid[0][0] == self.grid[0][1] == self.grid[0][2] == " X " or self.grid[0][0] == self.grid[0][1] == self.grid[0][2] == " O ":
            win = True
        ##row 2 win
        elif self.grid[1][0] == self.grid[1][1] == self.grid[1][2] == " X " or self.grid[1][0] == self.grid[1][1] == self.grid[1][2] == " O ":
            win = True
        ##row 3 win
        elif self.grid[2][0] == self.grid[2][1] == self.grid[2][2] == " X " or self.grid[2][0] == self.grid[2][1] == self.grid[2][2] == " O ":
            win = True
        ##col 1 win
        elif self.grid[0][0] == self.grid[1][0] == self.grid[2][0] == " X " or self.grid[0][0] == self.grid[1][0] == self.grid[2][0] == " O ":
            win = True
        ##col 2 win
        elif self.grid[0][1] == self.grid[1][1] == self.grid[2][1] == " X " or self.grid[0][1] == self.grid[1][1] == self.grid[2][1] == " O ":
            win = True
        ##col 3 win
        elif self.grid[0][2] == self.grid[1][2] == self.grid[2][2] == " X " or self.grid[0][2] == self.grid[1][2] == self.grid[2][2] == " O ":
            win = True
        ##diag 1 win
        elif self.grid[0][0] == self.grid[1][1] == self.grid[2][2] == " X " or self.grid[0][0] == self.grid[1][1] == self.grid[2][2] == " O ":
            win = True
        ## diag 2 win
        elif self.grid[0][2] == self.grid[1][1] == self.grid[2][0] == " X " or self.grid[0][2] == self.grid[1][1] == self.grid[2][0] == " O ":
            win = True

        return win

    def get_user_col(self):
        col_temp = input("Enter the col: ")
        while self.valid_col(col_temp):
            col_temp = input("Invalid entry use A B or C: ")
        return self.set_col(col_temp)

    def set_col(self, val):
        col_temp= None
        if val.upper() == "A":
            col_temp = 0
        elif val.upper() == "B":
            col_temp = 1
        elif val.upper() == "C":
            col_temp = 2
        return col_temp
    
    def valid_col(self, val):
        valid_in = True
        valid_choice = ["A", "a", "B", "b", "C", "c"]

        for choice in valid_choice:
            if val == choice:
                valid_in = False
                break
        return valid_in

    def get_user_row(self):
        row_temp = input("Enter the row: ")
        while self.valid_row(row_temp):
            row_temp = input("Invalid entry choose 1, 2, or 3: ")
        return self.set_row(row_temp)

    def set_row(self, val):
        row_temp = int(val)
        return row_temp - 1
    
    def valid_row(self, val):
        valid_in = True
        valid_choice = ["1", "2", "3"]
        for num in valid_choice:
            if val == num:
                valid_in = False
                break
        return valid_in
                            
    def set_piece(self, row, col, player):
        self.grid[row][col] = (f" {player.piece} ")

    def check_draw(self, move_count):
        draw = False
        if move_count > 8:
            draw = True
        return draw
    
        