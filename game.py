import tkinter as tk
from tkinter import simpledialog, messagebox as msg

# Initialize the game
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.configure(bg='pink')

# Get player names
player_x = simpledialog.askstring("Player X", "Enter name for Player X:") or "Player X"
player_o = simpledialog.askstring("Player O", "Enter name for Player O:") or "Player O"

# Game Variables
current_player = 'X'
winner = False
buttons = []

# Function to check for a winner
def check_winner():
    global winner
    for combo in [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]:
        if buttons[combo[0]]['text'] == buttons[combo[1]]['text'] == buttons[combo[2]]['text'] != '':
            for i in combo:
                buttons[i].config(bg="#2BA915")  # Neon green for winning combination
            winner_name = player_x if buttons[combo[0]]['text'] == 'X' else player_o
            loser_name = player_o if buttons[combo[0]]['text'] == 'X' else player_x
            msg.showinfo('Game Over', f'{winner_name} wins! \n{loser_name}, better luck next time! ')
            winner = True
            return

    if all(button['text'] != '' for button in buttons):
        msg.showinfo('Game Over', "It's a tie!\nWell played!")

# Function for button click
def click(index):
    if buttons[index]['text'] == '' and not winner:
        buttons[index]['text'] = current_player
        buttons[index]['fg'] = '#E74C3C' if current_player == 'X' else 'white'  # Neon red for X, white for O
        check_winner()
        toggle_player()

# Function to toggle player
def toggle_player():
    global current_player
    current_player = 'X' if current_player == 'O' else 'O'
    label.config(text=f'Turn: {player_x}' if current_player == 'X' else player_o)

# Function to reset the game
def reset_game():
    global winner, current_player
    winner = False
    current_player = 'X'
    label.config(text=f'Turn: {player_x}')
    for button in buttons:
        button.config(text='', bg='#1F1F1F', fg='#39FF14')  # Reset to neon-style buttons

# Create UI elements
label = tk.Label(root, text=f'Turn: {player_x}', font=('Courier', 20, 'bold'), bg='black', fg='#39FF14')  # Neon green text
label.grid(row=0, column=0, columnspan=3, pady=10)

# Create Tic-Tac-Toe buttons
for i in range(9):
    button = tk.Button(root, text='', font=('Courier', 24, 'bold'), width=6, height=2,
                       bg='#1F1F1F', fg='#39FF14', activebackground='black', activeforeground='black',
                       relief='flat', command=lambda i=i: click(i))  # Neon-style buttons
    button.grid(row=(i//3) + 1, column=i%3, padx=5, pady=5)
    buttons.append(button)

# Reset Button
reset_button = tk.Button(root, text='Reset', font=('Courier', 16, 'bold'), bg='#FF073A', fg='white',
                         activebackground="#00FBFF", activeforeground='black', command=reset_game)
reset_button.grid(row=4, column=0, columnspan=3, pady=10)

root.mainloop()
