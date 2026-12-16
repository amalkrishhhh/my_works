
import tkinter as tk
import random

number = random.randint(1, 100)
attempts = 0

def check_guess():
    global attempts

    try:
        guess = int(entry.get())
    except ValueError:
        result.config(text="Enter a valid number!")
        return

    if guess < 1 or guess > 100:
        result.config(text="Choose 1 to 100!")
        return

    attempts += 1
    count.config(text=f"Attempts: {attempts}")

    if guess < number:
        result.config(text="📈 Too Low! Try Higher!")
    elif guess > number:
        result.config(text="📉 Too High! Try Lower!")
    else:
        result.config(text="🎉 You Won! Congratulations!")

def restart():
    global number, attempts
    number = random.randint(1, 100)
    attempts = 0
    count.config(text="Attempts: 0")
    result.config(text="New Game! Start Guessing")
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Number Master")
root.geometry("400x450")
root.configure(bg="#172554")
root.resizable(False, False)

title = tk.Label(
    root, text="🎯 Number Master",
    font=("Arial", 25, "bold"),
    bg="#172554", fg="white"
)
title.pack(pady=25)

subtitle = tk.Label(
    root, text="Guess a number between 1 and 100",
    font=("Arial", 12),
    bg="#172554", fg="white"
)
subtitle.pack(pady=10)

entry = tk.Entry(
    root, font=("Arial", 20),
    justify="center", width=12
)
entry.pack(pady=20)

btn = tk.Button(
    root, text="GUESS",
    font=("Arial", 14, "bold"),
    bg="#38bdf8", fg="#172554",
    command=check_guess
)
btn.pack(pady=10)

result = tk.Label(
    root, text="Start Guessing!",
    font=("Arial", 14, "bold"),
    bg="#172554", fg="white"
)
result.pack(pady=20)

count = tk.Label(
    root, text="Attempts: 0",
    font=("Arial", 12),
    bg="#172554", fg="white"
)
count.pack(pady=10)

restart_btn = tk.Button(
    root, text="🔄 Restart Game",
    font=("Arial", 12),
    command=restart
)
restart_btn.pack(pady=20)

root.mainloop()

