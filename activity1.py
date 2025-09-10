board=[" "]*9
win=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show():
    for i in range(0,9,3):
        print("|".join(board[i:i+3]))
        if i<6: print("-+-+-")

turn="X"
for i in range(9):
    show()
    move=int(input(f"{turn}'s turn to choose a square (1-9 )"))-1

    if board[move] !=" ": print("place is already taken");continue
    board[move]=turn
    if any(board[a]==board[b]==board[c]==turn for a,b,c in win):
        show();print(f"{turn} is winner");break
    turn = "O" if turn=="X" else"X"
else:
    show();print("this is a tie")
