import tkinter as tk

from src.gamepkg3.target_game import rungame as target_game
from src.gamepkg3.snake_game import rungame as snake_game


def menu():

    root = tk.Tk()
    root.title("Game Collection")
    root.geometry("400x300")

    tk.Label(
        root,
        text="Choose Game",
        font=("Segoe UI",20,"bold")
    ).pack(pady=30)

    def play_target():
        root.destroy()
        target_game()

    def play_snake():
        root.destroy()
        snake_game()

    tk.Button(
        root,
        text="🎯 Click Target",
        width=20,
        height=2,
        command=play_target
    ).pack(pady=10)

    tk.Button(
        root,
        text="🐍 Snake",
        width=20,
        height=2,
        command=play_snake
    ).pack(pady=10)

    root.mainloop()