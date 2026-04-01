import random


#printing the board game, checks the value of each cell to print the position of 'X' or 'O'
def print_the_board(board):
   for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                print(3 * i + j + 1, end=" | ")
            elif board[i][j] == 'X':
                print("\033[1mX\033[0m", end=" | ")
            elif board[i][j] == 'O':
                print("\033[1mO\033[0m", end=" | ")
        print()
        if i != 2:
            print("-" * 9)
#REFERENCE- Python - Determine Tic-Tac-Toe winner. (n.d.). Stack Overflow. https://stackoverflow.com/questions/39922967/python-determine-tic-tac-toe-winner
#checks rows/columns/diagnals to see if any contain three consecutive 'X' or 'O'
def check_the_winner(board):
    # Checking the rows
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != ' ':
            return True 
#REFERENCE- Check tic tac toe. (n.d.). Gist. https://gist.github.com/soren667/112ffa4f515aef11eac50cc8fca45069
    # Checking the columns
    for col in range(len(board)):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != ' ':
            return True

  #REFERENCE FOR CHECKING THE DIAGONALS- S, H. V. (2024, February 21). Harshitha V S on LinkedIn: Tic tac toe def print_board(board): for row in board: print(". . .. https://www.linkedin.com/posts/harshitha-v-s-8abb782a1_tic-tac-toe-def-printboardboard-activity-7165927473644253185-QX4Z/
    # Checking the diagonals
    if (board[0][0] == board[1][1] == board[2][2] and board[0][0] != ' ') or \
       (board[0][2] == board[1][1] == board[2][0] and board[0][2] != ' '):
        return True

    return False
#user nested loops to iterate over each cell in the 'board'
def is_the_board_full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False #if the cell is empty, otherwise true
    return True

def show_the_player_status(current_player): #function to print current player's status, hence, prints a message indicating whose turn it is based on the current_player parameter.
    if current_player == 'X':
        print("Player's turn, make your move")
    else:
        print("Computer's turn, make your move")
# function for the player's action/movement      
#checks if provided position is valid and not already occupied, if valid it would then update the board with players markers (X/O) at specific positions
def player_action(board, position, player): 
    if 1 <= position <= 9:
        position -= 1
        row, col = divmod(position, 3)
        if board[row][col] == ' ':
            board[row][col] = player
            return True #if move is valid, otherwise false
    return False

def the_computer_action(board, player):# defines function for the computer action/movement 
    # This will check if there is a possible winning move for the computer, if found it would make that move
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = player
                if check_the_winner(board):
                    return
                else:
                    board[i][j] = ' '  # This will undo the move if it doesn't lead to a win

    # If no winning move found, make a random move
    while True:
        position = random.randint(1, 9)
        position -= 1
        row, col = divmod(position, 3)
        if board[row][col] == ' ':
            board[row][col] = player
            break

def ask_to_exit():
    response = input("Would you like to exit my game? (yes/no): ")
    return response.lower().startswith('y')

def main():
    while True:  # Loop for starting a new game or exiting the game
        board = [[' ' for _ in range(3)] for _ in range(3)]
        current_player = 'X'  # Player always goes first

        while True:  # Loop for playing a single game
            print_the_board(board)
            show_the_player_status(current_player)  # This will show the current player's position
            if current_player == 'X':
                position = int(input("What position would you like to make your move? (1-9): "))
                if player_action(board, position, 'X'):
                    if check_the_winner(board):
                        print_the_board(board)
                        print("Congratulations! You've won!")
                        if ask_to_exit():
                            return  # To exist the program when a winner is found
                        else:
                            break  # To start a new game when a winner is found
                    elif is_the_board_full(board):
                        print_the_board(board)
                        print("It's a tie!")
                        if ask_to_exit():
                            return  # To exit the program when the board is full
                        else:
                            break  # To start a new game when the board is full
                    current_player = 'O'
                else:
                    print("Invalid move! Try again.")
            else:
                the_computer_action(board, 'O')
                if check_the_winner(board):
                    print_the_board(board)
                    print("Oh no the computer wins!")
                    if ask_to_exit():
                        return  # To exit the program when a winner is found
                    else:
                        break  # To start a new game when a winner is found
                elif is_the_board_full(board):
                    print_the_board(board)
                    print("Ahhhh It's a tie!")
                    if ask_to_exit():
                        return  # Exit the program when the board is full
                    else:
                        break  # Start a new game when the board is full
                current_player = 'X'

if __name__ == "__main__":
    main()



