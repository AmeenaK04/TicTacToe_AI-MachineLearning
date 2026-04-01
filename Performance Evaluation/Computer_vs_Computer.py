import random
import math

# Board of 5x5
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

def is_the_board_full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True

def player_action(board, position, player):
    if 1 <= position <= 25:
        position -= 1
        row, col = divmod(position, 5)
        if board[row][col] == ' ':
            board[row][col] = player
            return True
    return False

def minimax_solution(board, depth, is_maximizing, player_marker, alpha, beta, max_depth):
    if check_the_winner(board) or depth == max_depth:
        if is_maximizing:
            return -10 + depth
        else:
            return 10 - depth
    elif is_the_board_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(5):
            for j in range(5):
                if board[i][j] == ' ':
                    board[i][j] = player_marker
                    score = minimax_solution(board, depth + 1, False, player_marker, alpha, beta, max_depth)
                    board[i][j] = ' '
                    best_score = max(score, best_score)
                    alpha = max(alpha, best_score)
                    if beta <= alpha:
                        break
        return best_score
    else:
        best_score = math.inf
        opponent_marker = 'X' if player_marker == 'O' else 'O'
        for i in range(5):
            for j in range(5):
                if board[i][j] == ' ':
                    board[i][j] = opponent_marker
                    score = minimax_solution(board, depth + 1, True, player_marker, alpha, beta, max_depth)
                    board[i][j] = ' '
                    best_score = min(score, best_score)
                    beta = min(beta, best_score)
                    if beta >= alpha:
                        break
        return best_score


def the_computer_action(board, player_marker, max_depth):
    if is_the_board_full(board):
        return

    best_score = -math.inf
    best_move = None
    opponent_marker = 'X' if player_marker == 'O' else 'O'

    for i in range(5):
        for j in range(5):
            if board[i][j] == ' ':
                board[i][j] = player_marker
                if check_the_winner(board) and player_marker == 'O':
                    board[i][j] = player_marker  # Make the winning move
                    return
                board[i][j] = ' '

    for i in range(5):
        for j in range(5):
            if board[i][j] == ' ':
                board[i][j] = opponent_marker
                if check_the_winner(board) and opponent_marker == 'X':
                    board[i][j] = player_marker  # Block the winning move
                    return
                board[i][j] = ' '

    available_moves = [(i, j) for i in range(5) for j in range(5) if board[i][j] == ' ']

    # Randomly shuffle the list of available moves to introduce randomness
    random.shuffle(available_moves)

    for move in available_moves:
        i, j = move
        board[i][j] = player_marker
        score = minimax_solution(board, 0, False, player_marker, -math.inf, math.inf, max_depth + 2)
        board[i][j] = ' '
        if score > best_score:
            best_score = score
            best_move = move

    if best_move:
        i, j = best_move
        board[i][j] = player_marker


def show_the_player_status(current_player):
    if current_player == 'X':
        print("Computer 1's turn")
    else:
        print("Computer 2's turn")


def the_welcome_message():
    print("Welcome to Tic-tac-toe")


def exit_game():
    print("Thank you for playing Tic-tac-toe. Goodbye!")
    exit()


def play_again():
    while True:
        choice = input("Would you like to play again? (yes/no): ").strip().lower()
        if choice == 'yes' or choice == 'y':
            return True
        elif choice == 'no' or choice == 'n':
            return False
        else:
            print("Invalid choice. Please enter 'yes' or 'no'.")


def main():
    while True:
        board = [[' ' for _ in range(5)] for _ in range(5)]
        players = ['X', 'O']

        the_welcome_message()

        player_marker = random.choice(players)  # Randomly assign player_marker
        print("Player's marker:", player_marker)

        # Computer vs Computer game
        current_player = 'X'  # Starting with player 'X'
        max_depth = 3  # Adjusted depth for faster moves, as 4 was a bit slow
#current state of the board is displayed
        while True:
            print_board_game(board)
            show_the_player_status(current_player)

            if current_player == 'X':  #if its 'X' players turn, computer 1's move is displayed, 'the_computer_action' function is called with 'X' as the player marker
                print("Computer 1's move:")
                the_computer_action(board, 'X', max_depth) 
            else:
                print("Computer 2's move:") #if its O's turn, computer 2's move is displayed, and 'the_computer action' function is called with 'O' as the player marker 
                the_computer_action(board, 'O', max_depth)

            if check_the_winner(board): #after each move, the game checks for winner/tie, winner on board=loop breaks
                print_board_game(board)
                if current_player == 'X':
                    print("Computer 1 wins!")
                else:
                    print("Computer 2 wins!")
                break
            elif is_the_board_full(board):
                print_board_game(board)
                print("It's a tie!")
                break

            current_player = 'O' if current_player == 'X' else 'X'

        if not play_again():
            exit_game()


if __name__ == "__main__":
    main()
