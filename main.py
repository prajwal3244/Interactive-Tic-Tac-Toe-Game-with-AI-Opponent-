import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.board = [" "]*9
        self.current_player = "X"
        self.mode = None
        self.scores = {"X": 0, "O": 0, "Draw": 0}

        self.create_mode_selection()

    def create_mode_selection(self):
        self.clear_window()
        tk.Label(self.root, text="Choose Game Mode", font=("Arial", 16)).pack(pady=10)
        tk.Button(self.root, text="Two Players", font=("Arial", 14), width=15, command=lambda: self.start_game("2P")).pack(pady=5)
        tk.Button(self.root, text="Player vs AI", font=("Arial", 14), width=15, command=lambda: self.start_game("AI")).pack(pady=5)

    def start_game(self, mode):
        self.mode = mode
        self.board = [" "] * 9
        self.current_player = "X"
        self.clear_window()

        # Scoreboard
        self.score_label = tk.Label(self.root, text=self.get_score_text(), font=("Arial", 12))
        self.score_label.grid(row=0, column=0, columnspan=3, pady=5)

        # Game board buttons
        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.root, text=" ", font=("Arial", 20), width=5, height=2,
                            command=lambda i=i: self.make_move(i))
            btn.grid(row=(i // 3) + 1, column=i % 3)
            self.buttons.append(btn)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def get_score_text(self):
        return f"X: {self.scores['X']} | O: {self.scores['O']} | Draw: {self.scores['Draw']}"

    def make_move(self, index):
        if self.board[index] != " ":
            return
        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player)

        if self.check_winner(self.current_player):
            self.scores[self.current_player] += 1
            messagebox.showinfo("Game Over", f"🎉 Player {self.current_player} wins!")
            self.reset_board()
            return
        elif " " not in self.board:
            self.scores["Draw"] += 1
            messagebox.showinfo("Game Over", "It's a draw!")
            self.reset_board()
            return

        self.current_player = "O" if self.current_player == "X" else "X"

        if self.mode == "AI" and self.current_player == "O":
            self.root.after(300, self.ai_move)

    def ai_move(self):
        available_moves = [i for i, spot in enumerate(self.board) if spot == " "]
        move = random.choice(available_moves)
        self.make_move(move)

    def check_winner(self, player):
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        return any(all(self.board[pos] == player for pos in combo) for combo in win_combinations)

    def reset_board(self):
        self.board = [" "] * 9
        for btn in self.buttons:
            btn.config(text=" ")
        self.current_player = "X"
        self.score_label.config(text=self.get_score_text())

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
