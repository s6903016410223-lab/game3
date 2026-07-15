import tkinter as tk
import random


def rungame():

    WIDTH = 800
    HEIGHT = 600

    root = tk.Tk()
    root.title("🎯 Click Target Game")
    root.geometry(f"{WIDTH}x{HEIGHT}")
    root.resizable(False, False)

    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#1e1e2f")
    canvas.pack()

    score = 0
    time_left = 30
    target = None

    score_label = tk.Label(
        root,
        text="Score : 0",
        font=("Segoe UI", 16, "bold"),
        bg="#1e1e2f",
        fg="white"
    )
    score_label.place(x=10, y=10)

    time_label = tk.Label(
        root,
        text="Time : 30",
        font=("Segoe UI", 16, "bold"),
        bg="#1e1e2f",
        fg="white"
    )
    time_label.place(x=650, y=10)

    # ------------------------
    # สร้างเป้า
    # ------------------------
    def new_target():
        nonlocal target

        if target is not None:
            canvas.delete(target)

        r = random.randint(25, 45)

        x = random.randint(r, WIDTH - r)
        y = random.randint(r + 40, HEIGHT - r)

        target = canvas.create_oval(
            x-r,
            y-r,
            x+r,
            y+r,
            fill="red",
            outline="white",
            width=3
        )

    # ------------------------
    # คลิก
    # ------------------------
    def click(event):
        nonlocal score

        items = canvas.find_overlapping(
            event.x,
            event.y,
            event.x,
            event.y
        )

        if target in items:
            score += 1
            score_label.config(text=f"Score : {score}")
            new_target()

    canvas.bind("<Button-1>", click)

    # ------------------------
    # เล่นใหม่
    # ------------------------
    def play_again():
        root.destroy()
        rungame()

    # ------------------------
    # กลับเมนู
    # ------------------------
    def back_menu():
        root.destroy()

        from src.gamepkg3.menu import menu
        menu()

    # ------------------------
    # จบเกม
    # ------------------------
    def game_over():

        canvas.delete("all")

        canvas.create_text(
            WIDTH//2,
            HEIGHT//2-70,
            text=f"GAME OVER\nScore : {score}",
            fill="yellow",
            font=("Segoe UI", 30, "bold")
        )

        replay_btn = tk.Button(
            root,
            text="🔄 Play Again",
            font=("Segoe UI", 14, "bold"),
            width=18,
            command=play_again
        )

        replay_btn.place(
            x=WIDTH//2-90,
            y=HEIGHT//2+10
        )

        menu_btn = tk.Button(
            root,
            text="🏠 Back to Menu",
            font=("Segoe UI", 14, "bold"),
            width=18,
            command=back_menu
        )

        menu_btn.place(
            x=WIDTH//2-90,
            y=HEIGHT//2+60
        )

    # ------------------------
    # Timer
    # ------------------------
    def timer():
        nonlocal time_left

        if time_left > 0:

            time_left -= 1

            time_label.config(
                text=f"Time : {time_left}"
            )

            root.after(
                1000,
                timer
            )

        else:
            game_over()

    new_target()

    root.after(
        1000,
        timer
    )

    root.mainloop()


if __name__ == "__main__":
    rungame()