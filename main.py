
import tkinter as tk
import random

# Colors
BG = "#0A1F49"
CARD = "#0A1F49"
PURPLE = "#48104E"
WHITE = "#ffffff"
GREEN = "#22C55E"
RED = "#EF4444"
BLUE = "#38BDF8"

# Game variables
user_score = 0
computer_score = 0

# Game logic
def game_win(user, computer):

    if user == computer:
        return "Draw"

    elif user == "Snake" and computer == "Water":
        return "Win"

    elif user == "Water" and computer == "Gun":
        return "Win"

    elif user == "Gun" and computer == "Snake":
        return "Win"

    else:
        return "Lose"


# Play game
def play_game(user):

    global user_score, computer_score

    computer = random.choice(["Snake", "Water", "Gun"])

    result = game_win(user, computer)

    user_choice.config(text=f"You chose: {user}")
    computer_choice.config(text=f"Computer chose: {computer}")

    if result == "Win":

        user_score += 1

        result_label.config(
            text="🎉 YOU WIN!",
            fg=GREEN
        )

    elif result == "Lose":

        computer_score += 1

        result_label.config(
            text="😢 YOU LOSE!",
            fg=RED
        )

    else:

        result_label.config(
            text="🤝 IT'S A DRAW!",
            fg=BLUE
        )

    score_label.config(
        text=f"Your Score: {user_score}     Computer Score: {computer_score}"
    )


# Reset game
def reset_game():

    global user_score, computer_score

    user_score = 0
    computer_score = 0

    user_choice.config(text="You chose: -")
    computer_choice.config(text="Computer chose: -")

    result_label.config(
        text="Choose your move!",
        fg=WHITE
    )

    score_label.config(
        text="Your Score: 0     Computer Score: 0"
    )


# Main Window
root = tk.Tk()
root.title("Snake Water Gun Game")
root.geometry("800x750")
root.configure(bg=BG)
root.resizable(True, True)


# Heading
tk.Label(
    root,
    text="🐍 💦 SNAKE WATER GUN 💦 🔫",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=25)


tk.Label(
    root,
    text="Choose your move and beat the computer!",
    font=("Arial", 11),
    bg=BG,
    fg="#A78BFA"
).pack()


# Game Card
card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=25
)
card.pack(padx=35, pady=25, fill="both", expand=True)


tk.Label(
    card,
    text="MAKE YOUR CHOICE",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(pady=15)


# Game Buttons
button_frame = tk.Frame(card, bg=CARD)
button_frame.pack(pady=20)


def create_game_button(text, emoji, command):
    return tk.Button(
        button_frame,
        text=f"{emoji}\n{text}",
        font=("Arial", 13, "bold"),
        bg=PURPLE,
        fg=WHITE,
        activebackground="#6D28D9",
        activeforeground=WHITE,
        width=9,
        height=3,
        relief="flat",
        cursor="hand2",
        command=command
    )


create_game_button(
    "Snake", "🐍",
    lambda: play_game("Snake")
).pack(side="left", padx=8)

create_game_button(
    "Water", "💧",
    lambda: play_game("Water")
).pack(side="left", padx=8)

create_game_button(
    "Gun", "🔫",
    lambda: play_game("Gun")
).pack(side="left", padx=8)


# Choices
user_choice = tk.Label(
    card,
    text="You chose: -",
    font=("Arial", 12),
    bg=CARD,
    fg=WHITE
)
user_choice.pack(pady=8)


computer_choice = tk.Label(
    card,
    text="Computer chose: -",
    font=("Arial", 12),
    bg=CARD,
    fg=WHITE
)
computer_choice.pack(pady=8)


# Result
result_label = tk.Label(
    card,
    text="Choose your move!",
    font=("Arial", 20, "bold"),
    bg=CARD,
    fg=WHITE
)
result_label.pack(pady=20)


# Score
score_label = tk.Label(
    card,
    text="Your Score: 0     Computer Score: 0",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg=BLUE
)
score_label.pack(pady=10)


# Reset Button
tk.Button(
    root,
    text="↻  Play Again / Reset",
    font=("Arial", 12, "bold"),
    bg="#334155",
    fg=WHITE,
    activebackground="#475569",
    activeforeground=WHITE,
    padx=25,
    pady=10,
    relief="flat",
    cursor="hand2",
    command=reset_game
).pack(pady=15)


# Footer
tk.Label(
    root,
    text="Made with Python + Tkinter",
    font=("Arial", 9),
    bg=BG,
    fg="#94A3B8"
).pack(pady=10)


# Run Application
root.mainloop()
