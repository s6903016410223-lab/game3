import tkinter as tk
import random

CELL_SIZE = 20
WIDTH = 600
HEIGHT = 400


def rungame():

    root = tk.Tk()
    root.title("🐍 Snake Game")
    root.resizable(False, False)

    canvas = tk.Canvas(
        root,
        width=WIDTH,
        height=HEIGHT,
        bg="black"
    )
    canvas.pack()

    root.focus_force()

    score = 0

    score_label = tk.Label(
        root,
        text="Score : 0",
        font=("Segoe UI", 14, "bold")
    )
    score_label.pack()

    snake = [(5, 5), (4, 5), (3, 5)]
    direction = "Right"

    food = (
        random.randint(0, WIDTH // CELL_SIZE - 1),
        random.randint(0, HEIGHT // CELL_SIZE - 1)
    )

    game_over = False

    # ------------------------
    # วาดงู
    # ------------------------
    def draw():

        canvas.delete("all")

        # อาหาร
        x, y = food

        canvas.create_oval(
            x * CELL_SIZE,
            y * CELL_SIZE,
            (x + 1) * CELL_SIZE,
            (y + 1) * CELL_SIZE,
            fill="red"
        )

        # งู
        for i, (x, y) in enumerate(snake):

            color = "green"

            if i == 0:
                color = "lime"

            canvas.create_rectangle(
                x * CELL_SIZE,
                y * CELL_SIZE,
                (x + 1) * CELL_SIZE,
                (y + 1) * CELL_SIZE,
                fill=color,
                outline="black"
            )

    # ------------------------
    # เปลี่ยนทิศ
    # ------------------------
    def change_direction(event):

        nonlocal direction

        key = event.keysym.lower()

        if key == "w" and direction != "Down":
            direction = "Up"

        elif key == "s" and direction != "Up":
            direction = "Down"

        elif key == "a" and direction != "Right":
            direction = "Left"

        elif key == "d" and direction != "Left":
            direction = "Right"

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
    # Game Over
    # ------------------------
    def end_game():

        nonlocal game_over

        game_over = True

        canvas.create_rectangle(
            100,
            100,
            500,
            320,
            fill="gray20",
            outline="white",
            width=2
        )

        canvas.create_text(
            300,
            150,
            text="GAME OVER",
            fill="yellow",
            font=("Segoe UI", 24, "bold")
        )

        canvas.create_text(
            300,
            190,
            text=f"Score : {score}",
            fill="white",
            font=("Segoe UI", 18)
        )

        replay_btn = tk.Button(
            root,
            text="🔄 Play Again",
            width=18,
            command=play_again
        )

        replay_btn.place(
            x=220,
            y=240
        )

        menu_btn = tk.Button(
            root,
            text="🏠 Back to Menu",
            width=18,
            command=back_menu
        )

        menu_btn.place(
            x=220,
            y=280
        )

    # ------------------------
    # เคลื่อนที่
    # ------------------------
    def move():

        nonlocal food
        nonlocal score

        if game_over:
            return

        head_x, head_y = snake[0]

        if direction == "Up":
            head_y -= 1

        elif direction == "Down":
            head_y += 1

        elif direction == "Left":
            head_x -= 1

        elif direction == "Right":
            head_x += 1

        new_head = (head_x, head_y)

        # ชนกำแพง
        if (
            head_x < 0
            or head_x >= WIDTH // CELL_SIZE
            or head_y < 0
            or head_y >= HEIGHT // CELL_SIZE
        ):
            end_game()
            return

        # ชนตัวเอง
        if new_head in snake:
            end_game()
            return

        snake.insert(
            0,
            new_head
        )

        # กินอาหาร
        if new_head == food:

            score += 1

            score_label.config(
                text=f"Score : {score}"
            )

            while True:

                food = (
                    random.randint(
                        0,
                        WIDTH // CELL_SIZE - 1
                    ),
                    random.randint(
                        0,
                        HEIGHT // CELL_SIZE - 1
                    )
                )

                if food not in snake:
                    break

        else:
            snake.pop()

        draw()

        root.after(
            120,
            move
        )

    draw()

    root.bind("<w>", change_direction)
    root.bind("<a>", change_direction)
    root.bind("<s>", change_direction)
    root.bind("<d>", change_direction)

    root.bind("<W>", change_direction)
    root.bind("<A>", change_direction)
    root.bind("<S>", change_direction)
    root.bind("<D>", change_direction)

    move()

    root.mainloop()


if __name__ == "__main__":
    rungame()