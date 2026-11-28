def Is_Win(board):
    #check rows
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2]:
            a = board[i][0]
            if a == ' ':
                return False
            elif a == "X":
                return 1
            elif a == "O":
                return -1

    

    #check cols
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j]:
            a = board[0][j]
            if a == " ":
                return False
            elif a == "X":
                return 1
            elif a == "Y":
                return -1
            

    #check diag
    if (board[0][0] == board[1][1] == board[2][2]) or (board[2][0] == board[1][1] == board[0][2]):
        a = board[1][1]
        if a == " ":
            return False
        elif a == "X":
            return 1
        elif a == "O":
            return -1


    return False


def show_board(board):
    for row in range(len(board)):
        print(board[row][0] + " | "+board[row][1]+" | "+board[row][2])
        if row <= 1:
            print("---------")


def fill_input(board, intake, letter):
    i = int(intake[1]) - 1 
    j = int(intake[2]) - 1
    board[i][j] = letter


def Is_Full(board):
    for row in range(3):
        for col in range(3):
            if board[row][col] == " ":
                return False

    return True


def call_comp(board):
    for row in range(3):
        for col in range(3):
            if board[row][col] == " ":
                board[row][col] = "O"
                return
     

#    fill_input(board, intake, "O")




board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

print("\n\nTo choose any position use the format of a11/a22/a31,etc.\n")

show_board(board)

while True:
    intake = input("\n Input: ")
    i = int(intake[1]) - 1
    j = int(intake[2]) - 1
    if board[i][j] != " ":
        print("ALREADY TAKEN!!")
        continue
    
    fill_input(board, intake, "X")
    show_board(board)

    print("\n\nOpponents Turn: \n")
    call_comp(board)
    show_board(board)

    if Is_Full(board) or Is_Win(board):
        break


if Is_Win(board) == 1:
    print("\nYou win!")
elif Is_Win(board) == -1:
    print("\nYou Lose!")  
elif Is_Full(board):
    print("Draw!")



