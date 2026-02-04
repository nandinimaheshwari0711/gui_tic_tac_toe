# gui_tic_tac_toe.py
import tkinter as tk

current_player = "X"
board = [""] * 9

def check_winner():
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] != "":
            return True
    return False

def click(i):
    global current_player
    if board[i] == "":
        board[i] = current_player
        buttons[i].config(text=current_player)

        if check_winner():
            status.config(text=f"Player {current_player} wins!")
            disable_buttons()
            return

        current_player = "O" if current_player == "X" else "X"
        status.config(text=f"Player {current_player}'s turn")

def disable_buttons():
    for btn in buttons:
        btn.config(state="disabled")

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("300x350")

status = tk.Label(root, text="Player X's turn", font=("Arial", 14))
status.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = []
for i in range(9):
    btn = tk.Button(frame, text="", width=8, height=4,
                    command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()
