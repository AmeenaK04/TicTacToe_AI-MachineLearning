#ONLY PLAY UNDER X- YES/NO, O- YES/NO DOES NOT WORK EFFECTIVELY 
import random

#nested loops to iterate over each cell in 3x3 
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
def check_the_winner(board):
    # Checking the rows
    #checks rows/columns/diagnals to see if any contain three consecutive 'X' or 'O'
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

#nested loops to iterate over each cell in the board
def is_the_board_full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False #false if cell is empty, otherwise true 
    return True

def show_the_player_status(current_player): #function defined to print the current player's status, who's turn is it 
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
            return True #if move is valid returns true, if not false
    return False

def the_computer_action(board, player):
    # 1: Check if there is a move to win the game, if yes play it.
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = player
                if check_the_winner(board):
                    return

                # Undo the move if it doesn't lead to a win
                board[i][j] = ' '

    # 2: If not, check for a move to block the opponent’s (human) game, if yes block it.
    opponent = 'X' if player == 'O' else 'O'
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = opponent
                if check_the_winner(board):
                    board[i][j] = player  # Block the opponent's winning move
                    return
                else:
                    board[i][j] = ' '  # Undo the move if it doesn't block the opponent's win

    # 3: If the central space is unoccupied, claim it.
    if board[1][1] == ' ':
        board[1][1] = player
        return

    # 4: If none of the above moves exist, just place the marker on any empty cell.
    while True:
        position = random.randint(1, 9)
        position -= 1
        row, col = divmod(position, 3)
        if board[row][col] == ' ':
            board[row][col] = player
            break

def ask_to_play_again():
    response = input("Would you like to play again? (yes/no): ")
    return response.lower().startswith('y')

#main function to control flow of the game 
#it initialises the game board and starts the game loop
#printing the board showing the players status and handles player and computer alternately
#Checks for a winner or a tie after each move and asks if the plaeyr would like to play again-loop
def main():
    while True:
        player_choice = input("Do you want to make the first move? (yes/no): ")
        if player_choice.lower().startswith('y'):
            current_player = 'X'
        else:
            current_player = 'O'

        marker_choice = input("Choose your marker (X/O): ")
        if marker_choice.upper() == 'X':
            player_marker = 'X'
            computer_marker = 'O'
        else:
            player_marker = 'O'
            computer_marker = 'X'

        board = [[' ' for _ in range(3)] for _ in range(3)]

        while True:
            print_the_board(board)
            show_the_player_status(current_player)

            if current_player == player_marker:
                position = int(input("What position would you like to make your move? (1-9): "))
                if player_action(board, position, player_marker):
                    if check_the_winner(board):
                        print_the_board(board)
                        print("Congratulations! You've won!")
                        break
                    elif is_the_board_full(board):
                        print_the_board(board)
                        print("It's a tie!")
                        break
                    current_player = computer_marker
                else:
                    print("Invalid move! Try again.")
            else:
                the_computer_action(board, computer_marker)
                if check_the_winner(board):
                    print_the_board(board)
                    print("Oh no the computer wins!")
                    break
                elif is_the_board_full(board):
                    print_the_board(board)
                    print("Ahhhh It's a tie!")
                    break
                current_player = player_marker

        if not ask_to_play_again():
            break

if __name__ == "__main__": #ensures the 'main function is called 
    main()