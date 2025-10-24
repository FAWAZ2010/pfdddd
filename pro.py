import tkinter as tk
import random

# Initialize counters
rock_count = 0
paper_count = 0
scissors_count = 0

# Function to update counters
def update_counter(choice):
    global rock_count, paper_count, scissors_count
    if choice == 'Rock':
        rock_count += 1
    elif choice == 'Paper':
        paper_count += 1
    elif choice == 'Scissors':
        scissors_count += 1
    counter_label.config(text=f"Rock: {rock_count} | Paper: {paper_count} | Scissors: {scissors_count}")

# Function to play the game
def play(user_choice):
    options = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(options)
    update_counter(user_choice)

    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result = "You win!"
    else:
        result = "Computer wins!"

    result_label.config(text=f"You chose: {user_choice}\nComputer chose: {computer_choice}\n{result}")

# Function to reset game and counters
def reset_game():
    global rock_count, paper_count, scissors_count
    rock_count = paper_count = scissors_count = 0
    result_label.config(text="Make your move!")
    counter_label.config(text="Rock: 0 | Paper: 0 | Scissors: 0")

# GUI setup
root = tk.Tk()
root.title("Rock, Paper, Scissors")
root.geometry("350x300")
root.resizable(False, False)

# Title
title_label = tk.Label(root, text="Rock, Paper, Scissors", font=("Arial", 16))
title_label.pack(pady=10)

# Result display
result_label = tk.Label(root, text="Make your move!", font=("Arial", 12), wraplength=300)
result_label.pack(pady=10)

# Counter display
counter_label = tk.Label(root, text="Rock: 0 | Paper: 0 | Scissors: 0", font=("Arial", 12))
counter_label.pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

choices = ['Rock', 'Paper', 'Scissors']
for choice in choices:
    btn = tk.Button(button_frame, text=choice, width=10, command=lambda c=choice: play(c))
    btn.pack(side=tk.LEFT, padx=5)

# Reset button
reset_btn = tk.Button(root, text="Reset", command=reset_game)
reset_btn.pack(pady=10)

root.mainloop()