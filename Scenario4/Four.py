#ONLY PLAY UNDER X- YES/NO, O- YES/NO DOES NOT WORK EFFECTIVELY 
import random
import math

#board of 5x5
def print_board_game(board):
    for i in range(5):
        for j in range(5):
            if board[i][j] == ' ':
                print(f"{5 * i + j + 1:2}", end=" | ")
            elif board[i][j] == 'X':
                print("\033[1mX\033[0m".center(4), end=" | ")
            elif board[i][j] == 'O':
                print("\033[1mO\033[0m".center(4), end=" | ")
        print()
        if i != 4:
            print("-" * (5 * 4 + 1))


def check_the_winner(board):
    # Checking the rows
    #checks rows/columns/diagnals, returns true if theres a winner, otherwise false
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != ' ':
            return True

    # Checking the columns
    for col in range(len(board)):
        if board[0][col] == board[1][col] == board[2][col] == board[3][col] == board[4][col] and board[0][col] != ' ':
            return True

    # Checking the diagonals
    if (board[0][0] == board[1][1] == board[2][2] == board[3][3] == board[4][4] and board[0][0] != ' ') or \
       (board[0][4] == board[1][3] == board[2][2] == board[3][1] == board[4][0] and board[0][4] != ' '):
        return True

    return False

#checks if the board is full (no empty spaces left), returns true if the board is full, if not false
def is_the_board_full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True

#allows the player to make a move by updating the board with their marker (X or O) at specific positions, returns ture if move vlid, otherwise false
def player_action(board, position, player):
    if 1 <= position <= 25:
        position -= 1
        row, col = divmod(position, 5)
        if board[row][col] == ' ':
            board[row][col] = player
            return True
    return False

#Impliments the minimax algoirthm with alpha-beta pruning to determine the best move for the computer, 
#recursively evaluates the game tree and assigns a score to each possible move based on the current game state, returning best score for the current player 
def minimax_solution(board, depth, is_maximizing, player_marker, alpha, beta, max_depth): #board(current state of baord), depth(current depth in game tree),is_maximizing(boolean flag indicating whether the current player is maximising/minimising), alpha/beta(alpha-beta pruning),max_depth(maximum depth to search game tree)
    if check_the_winner(board) or depth == max_depth: #current game is a winning state for either player or if the maximum depth has been reached, fucntion returns a score 
        if is_maximizing:                             #if true, score is decreased with depth to prioritise faster wins for maxisiming player
            return -10 + depth  # Minimize depth for faster wins                # if is_minimizing is false, score is increased with depth to priotise slower losses for minimising player
        else:
            return 10 - depth  # Maximize depth for slower losses
    elif is_the_board_full(board):
        return 0  # gives a draw

    if is_maximizing: #is_maximizing == true, the function looks into all the possible moves by placing the player's marker in each empty cell of the board
        best_score = -math.inf
        for i in range(5):
            for j in range(5):
                if board[i][j] == ' ':
                    board[i][j] = player_marker                                                             #for each possible move it recursively calls 'minimax_solution' 
                    score = minimax_solution(board, depth + 1, False, player_marker, alpha, beta, max_depth) #with updated board and switches 'is_maximizing' to 'false' for computer's turn
                    board[i][j] = ' '
                    best_score = max(score, best_score) #updates best_score with maximum of the current score and best score and the best score found so far 
                    alpha = max(alpha, best_score) #performing alpha-beta pruning by updating 'alpha' with maximum of 'alpha' and 'best_score' and checks if 'beta' 
                    if beta <= alpha:              #and checks if 'beta' is ≤ to 'alpha' to determine whether to prune the subtree
                        break
        return best_score #function returns the best score found for the current player's move
    else:
        best_score = math.inf
        opponent_marker = 'X' if player_marker == 'O' else 'O'
        for i in range(5):
            for j in range(5):
                if board[i][j] == ' ':
                    board[i][j] = opponent_marker
                    score = minimax_solution(board, depth + 1, True, player_marker, alpha, beta, max_depth) #REFERENCE FOR ALPHA BETA PRUNING- Solved So I have made my tic tac toe game able to print work | Chegg.com. (n.d.). https://www.chegg.com/homework-help/questions-and-answers/made-tic-tac-toe-game-able-print-work-boards-5-spaces-however-unsure-ai-smart-enough-able--q110959210
                    board[i][j] = ' '
                    best_score = min(score, best_score)
                    beta = min(beta, best_score)
                    if beta >= alpha:
                        break
        return best_score


def the_computer_action(board, player_marker, max_depth):
    if is_the_board_full(board):
        return  # There's no more moves if the board is full

    best_score = -math.inf #initialise 'best_score', to negatively infinity ('maths.inf), will be used to track the best score found during the search 
    best_move = None #store co-ordinates of the best move found
    opponent_marker = 'X' if player_marker == 'O' else 'O' #computers marker 

    # If the computer can win, make the winning move immediately
    for i in range(5):
        for j in range(5):
            if board[i][j] == ' ':
                board[i][j] = player_marker
                if check_the_winner(board) and player_marker == 'O':
                    board[i][j] = player_marker  # Make the winning move
                    return
                board[i][j] = ' '

    # If the player is about to win, block their move immediately
    for i in range(5):
        for j in range(5):
            if board[i][j] == ' ':
                board[i][j] = opponent_marker
                if check_the_winner(board) and opponent_marker == 'X':
                    board[i][j] = player_marker  # Block the winning move
                    return
                board[i][j] = ' '

    # Generate a list of available moves, contains tuples representing co-ordinates of empty cells on the board
    available_moves = [(i, j) for i in range(5) for j in range(5) if board[i][j] == ' ']

    # Randomly shuffle the list of available moves to introduce randomness
    random.shuffle(available_moves)

    # If no immediate winning or blocking move is available, function iterates over available moves, use minimax to find the best move with increased depth
    for move in available_moves:
        i, j = move
        board[i][j] = player_marker                                                                  #temporarily places the computer's marker in the corresponding cell, calculating the score using the minimax algorithm
        score = minimax_solution(board, 0, False, player_marker, -math.inf, math.inf, max_depth + 2) # With increased depth (max_depth + 2), and then removes the marker from the cell.
        board[i][j] = ' '
        if score > best_score:
            best_score = score
            best_move = move
#best move is found, computer places its marker in the cell on the board, making the determind move.
    if best_move:
        i, j = best_move
        board[i][j] = player_marker


def show_the_player_status(current_player):#prints current player's status
    if current_player == 'X':
        print("Player's turn")
    else:
        print("Computer's turn")


def the_welcome_message():
    print("Welcome to Tic-tac-toe")

#exit
def exit_game():
    print("Thank you for playing Tic-tac-toe. Goodbye!")
    exit()

#play again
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
    while True:
        board = [[' ' for _ in range(5)] for _ in range(5)] #initialises the board as 5x5 grid filled with empty spaces
        players = ['X', 'O']

        the_welcome_message()

        player_marker = input("Choose your marker (X/O): ").upper() #user choice of X or O
        if player_marker not in players:
            print("Invalid marker selection. Defaulting to 'X'.")
            player_marker = 'X'

        # This is the player selection
        while True:
            player_choice = input(
                "Would you like to go first? (yes/no): ").strip().lower()
            if player_choice == 'yes' or player_choice == 'y':
                current_player = player_marker
                break
            elif player_choice == 'no' or player_choice == 'n':
                current_player = 'X' if player_marker == 'X' else 'O'
                break
            else:
                print("Invalid choice. Please enter 'yes' or 'no'.") #continue prompting until a valid choice is made

        max_depth = 4  # Sets the maximum depth for the minmax algorithm, value can adjust to control the search depth in game tree

        # If the player chooses to go second, the computer makes the first move
        if player_choice == 'no' or player_choice == 'n': #checking if its not the players turn
            the_computer_action(board, 'X' if player_marker == 'O' else 'O', max_depth)
            current_player = 'X' if player_marker == 'X' else 'O'
#Enter a loop game is played until win or draw occurs 
        while True: 
            print_board_game(board)
            show_the_player_status(
                current_player)  # Will show current player's status
            if current_player == player_marker:
                position = int(input("Enter position (1-25): "))
                if player_action(board, position, player_marker): #prompts for a position input, validates the move and checks for a win or draw, switches to the player's turn
                    if check_the_winner(board):
                        print_board_game(board)
                        print("Congratulations! You won!")
                        break
                    elif is_the_board_full(board):
                        print_board_game(board)
                        print("It's a tie!")
                        break
                    current_player = 'O' if current_player == 'X' else 'X'
                else:
                    print("Invalid move! Try again.")
            else:
                the_computer_action(board, #computer calculates the best move using the minimac algorithm with alpha-beta pruning, making a move, so it checks for a win/draw and switches the player's turn
                                    'O' if player_marker == 'X' else 'X', max_depth)
                if check_the_winner(board):
                    print_board_game(board)
                    print("Computer wins!")
                    break
                elif is_the_board_full(board):
                    print_board_game(board)
                    print("It's a tie!")
                    break
                current_player = player_marker

        if not play_again(): #play again?
            exit_game() #exit


if __name__ == "__main__":
    main()