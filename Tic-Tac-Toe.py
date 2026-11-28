def Is_Win(board):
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


board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

print("\n\nTo choose any position use the format of a11/a22/a31,etc.\n")

show_board(board)

while True:
    intake = input("\n Input: ")
    fill_input(board, intake, "X")
    show_board(board)


    if Is_Full(board) or Is_Win(board):
        break




#if Is_Win(board):
#    print("The winner is "+Win_checker())   



