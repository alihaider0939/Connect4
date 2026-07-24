
from typing import List, Optional

ROWS = 6
COLS = 7

class ConnectFour:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [[" " for _ in range(COLS)] for _ in range(ROWS)]
        self.current = "R"
        self.moves = []

    def display(self):
        print("\n " + "   ".join(map(str, range(COLS))))
        for row in self.board:
            print("| " + " | ".join(row) + " |")
        print("-" * (COLS * 4 + 1))

    def valid_moves(self):
        return [c for c in range(COLS) if self.board[0][c] == " "]

    def drop_piece(self, col: int) -> bool:
        if col not in self.valid_moves():
            return False
        for r in range(ROWS - 1, -1, -1):
            if self.board[r][col] == " ":
                self.board[r][col] = self.current
                self.moves.append((r, col))
                return True
        return False

    def switch_player(self):
        self.current = "Y" if self.current == "R" else "R"

    def is_draw(self):
        return not self.valid_moves()

    def check_winner(self) -> Optional[str]:
        dirs = [(1,0),(0,1),(1,1),(1,-1)]
        for r in range(ROWS):
            for c in range(COLS):
                p = self.board[r][c]
                if p == " ":
                    continue
                for dr, dc in dirs:
                    ok = True
                    for i in range(1,4):
                        rr = r + dr*i
                        cc = c + dc*i
                        if not (0 <= rr < ROWS and 0 <= cc < COLS):
                            ok = False
                            break
                        if self.board[rr][cc] != p:
                            ok = False
                            break
                    if ok:
                        return p
        return None

def main():
    game = ConnectFour()
    while True:
        game.display()
        print(f"Player {game.current}'s turn")
        try:
            col = int(input("Choose column (0-6): "))
        except ValueError:
            print("Enter a number.")
            continue

        if not game.drop_piece(col):
            print("Invalid move.")
            continue

        winner = game.check_winner()
        if winner:
            game.display()
            print(f"Player {winner} wins!")
            break

        if game.is_draw():
            game.display()
            print("Draw!")
            break

        game.switch_player()

if __name__ == "__main__":
    main()
