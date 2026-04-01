#ONLY PLAY UNDER X- YES/NO, O- YES/NO DOES NOT WORK EFFECTIVELY 
import random
import math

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

#iterates through each cell on the board 
def is_the_board_full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False #if cell is empty returns false, if not true 
    return True

# function for the player's action/movement      
#checks if provided position is valid and not already occupied, if valid it would then update the board with players markers (X/O) at specific positions
def player_action(board, position, player):
    if 1 <= position <= 9:
        position -= 1
        row, col = divmod(position, 3)
        if board[row][col] == ' ':
            board[row][col] = player
            return True
    return False

def minimax_solution(board, depth, is_maximizing, player_marker):
    if check_the_winner(board): 
        if is_maximizing: #if its true-means maximising the player;s turn (trying to maximise the score)
            return -10 + depth  # Minimize depth for faster wins, returns this
        else:
            return 10 - depth  # Maximize depth for slower losses, depth is subtracted to prioritise slower losses at lower depths 
    elif is_the_board_full(board): #returns 'true' means ending game in a draw 
        return 0  # gives a draw with this return

    #REFERENCE TO MIN MAX ALGORITHM - Min Max Algorithm in Python - TAE. (n.d.). https://www.tutorialandexample.com/min-max-algorithm-in-python
    #Non of the base cases met, function recursively explores possible moves by consideration of all the empty cells on the board
    if is_maximizing: #if 'true', maximises player's turn (trying to maximise the score)
        best_score = -math.inf
        if player_marker == 'O': #iterates over empty cells and tries placing the maximising player's makrers (X or O) in each cell
            opponent_marker = 'X'
        else:
            opponent_marker = 'O'
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = opponent_marker
                    score = minimax_solution(board, depth + 1, False, opponent_marker) #for each of the placement it recursively calls 'minimax_solution' with 'is_maximising', (Computers turn)Set to false, upadtes the depth, retrieves score
                    board[i][j] = ' '                                                  #'is_maximising' 'False' its minimising the player's turn (trying to minimize the maximizing player's score)
                    best_score = max(score, best_score)                                #keeps track of maximum score obtained among all possible moves
        return best_score
    else:
        best_score = math.inf
        #opponent_marker = 'X' if player_marker == 'O' else 'O'
        if player_marker == 'O':
            opponent_marker = 'X'
        else:
            opponent_marker = 'O'
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = opponent_marker
                    score = minimax_solution(board, depth + 1, True, opponent_marker) #considers opponents marker instead, recursively calls 'minimax_solution' with 'is_maximizing' set to 'true'
                    board[i][j] = ' '                                                 #updates the depth and retrives the score, keeping track of minimum score obtained among all possible moves 
                    best_score = min(score, best_score)
        return best_score #returns best score obtained, if 'is_maximizing' set to 'true' it returns maximum score, and if 'is_maximizing' is 'false' it retuns the minimum score

# its maximising, need to minimise based on the player symbol
def the_computer_action(board, player_marker):
    if is_the_board_full(board):
        return  # No more moves if the board is full
#selects the best move for the computer using the minimax algoirthm, whilst updating the board with the computer's marker at the selected postion 
    if player_marker == 'X':
        best_score = -math.inf
        best_move = None
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = player_marker
                    score = minimax_solution(board, 0, False, player_marker)
                    board[i][j] = ' '
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)

        if best_move:
            board[best_move[0]][best_move[1]] = player_marker

    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = player_marker
                    score = minimax_solution(board, 0 , True, player_marker)
                    board[i][j] = ' '
                    if score < best_score:
                        best_score = score
                        best_move = (i, j)

        if best_move:
            board[best_move[0]][best_move[1]] = player_marker


#helper function for displaying messages, existing the game, asking the player if they want to play again.
def show_the_player_status(current_player):
    if current_player == 'X':
        print("Player's turn")
    else:
        print("Computer's turn")


def the_welcome_message():
    print("Welcome to Tic-tac-toe")


def exit_game():
    print("Thank you for playing Tic-tac-toe. Goodbye!")
    exit()


def play_again():
    while True:
        choice = input(
            "Would you like to play again? (yes/no): ").strip().lower()
        if choice == 'yes' or choice == 'y':
            return True
        elif choice == 'no' or choice == 'n':
            return False
        else:
            print("Invalid choice. Please enter 'yes' or 'no'.")


def main():
    while True: #loop ensures game continues until player says no
        board = [[' ' for _ in range(3)] for _ in range(3)]
        players = ['X', 'O'] #possible markers 

        the_welcome_message()
        # Player selection
        while True: #determins who goes first 
            player_choice = input(
                "Would you like to go first? (yes/no): ").strip().lower()
            if player_choice == 'yes' or player_choice == 'y':
                current_player = 'X'
                break
            elif player_choice == 'no' or player_choice == 'n':
                current_player = 'O'
                break
            else:
                print("Invalid choice. Please enter 'yes' or 'no'.") #input is invalid, loop continues until valid choice is made
        player_marker = input("Choose your marker (X/O): ").upper()
        if player_marker not in players:
            print("Invalid marker selection. Defaulting to 'X'.")
            player_marker = 'X'


# If the player chooses to go second, the computer makes the first move
        if current_player == 'O':
            the_computer_action(board, 'X' if player_marker == 'O' else 'O')
            current_player = 'X' if player_marker == 'X' else 'O' #updated based on who's going first 

        while True:
            print_the_board(board) #current state of the board 
            show_the_player_status(
                current_player)  # Show current player's status
            if current_player == player_marker: #if its the player's turn
                position = int(input("Enter position (1-9): ")) 
                if player_action(board, position, player_marker): #position is valid, move is succesful, the player_action is updated
                    if check_the_winner(board): #after every move, checks winner
                        print_the_board(board)
                        print("Congratulations! You won!") #message print
                        break
                    elif is_the_board_full(board): #or draw 
                        print_the_board(board)
                        print("It's a tie!")  #message print
                        break
                    current_player = 'O' if current_player == 'X' else 'X'
                else:
                    print("Invalid move! Try again.")
            else:
                the_computer_action(board,   #computer's turn- makes a move 
                                    'O' if player_marker == 'X' else 'X')
                if check_the_winner(board): #checks winner 
                    print_the_board(board)
                    print("Computer wins!")
                    break
                elif is_the_board_full(board):
                    print_the_board(board)
                    print("It's a tie!") #or draw
                    break
                current_player = player_marker

        if not play_again():
            exit_game() #exit the game

if __name__ == "__main__":
    main()


#MINI MAX- it will determines all the potential actions to make in the future as it will maximise the player's chances of winning or reduce the computer's chances of winning.
#It moves through the game tree recursively until it reaches a terminal state (win, lose, or draw), at which point it scores every move according to how the game turns out. 
#Next, when it is the player's turn, it chooses the move with the highest score, and when it is the computers turn, it chooses the move with the lowest score. 
#Therefore, the computer player can decide how best to play strategically.