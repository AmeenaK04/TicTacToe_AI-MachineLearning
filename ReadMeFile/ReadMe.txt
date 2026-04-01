READ ME FILE FOR:Artificial Intelligence & Machine Learning 1- Tic-Tac-Toe

Project Description:
The purpose of this project is to assess the practical application of machine learning models and AI algorithms in the creation of expert systems. Building a system that can complete complicated tasks on its own.
The system must be able to demonstrate its proficiency when combined with different models, therefore a performance evaluation component will be incorporated. 
The performance evaluation will serve as a tangible benchmark to assess the effectiveness of the expert system in practical scenarios.
The goal of this project is to create a Tic-Tac-Toe game-playing system with a Think-Act Cycle. This entails observing the game environment, deducing its rules, and making well-considered actions in response. 
The system goes through the following scenarios:

Scenario 1: 
To design a simple level game, create a 3x3 board that is initially empty. Player 1 is a person, and Player 2 is a computer. The first player to move is player1 (human), then player2 (computer).
To mark their position on an empty cell, player 1 (a person) uses 'X' and player 2 (a computer) uses 'O'. Following each move, the board's current status is shown.
When a player wins or if there is a draw, the game is over. The machine, known as Player2, randomly positions its letter on any blank grid.
A slot that has already been used by someone else cannot be replaced by the players.The numbers 1-9 are used to identify the positions on the board.

Scenario 2:
Extends Scenario 1 with a rule-based algorithm for player 2 (computer). Player 2 follows specific rules during its turn. Check for a move to win the game. If not, check for a move to block the opponent's (human) game.
Claim the central space if unoccupied. Otherwise, place the marker on any empty cell. Player1 (human) can choose to make the first move and select 'X' or 'O' as their marker.

Scenario 3:
Implements a Mini-Max algorithm for decision-making by player 2 (computer). The algorithm aims to choose the most optimal move in every given situation.
Player2 (computer) never loses the game and either wins or brings the game to a draw. The game result is displayed at the end, indicating the winner or a tie.

Scenario 4:
Extends the game to a 5x5 board, where a player wins if five designated letters appear consecutively in a row, column, or diagonal. Incorporate alpha-beta pruning to ensure an optimal search in large space and speed up the game tree search.
Player 2 (computer) must never lose the game and aims to either win or bring the game to a tie.

 
How to install and run the program:
. Installing IDLE Shell 3.11.0
. Open up Visual Studio Code/install VSCode 
. Download the folder by unzipping and open the folder on VSCode 
. Open up the terminal and click on any folders example Scenario1, and click on the py file
. Run the code
. Once the game has been played, move onto the next scenario's and run the code in the terminal until all four scenario's are completed
. Make sure to 'Ctrl C' after each Scenario


Speed- How quick is the game with depth change 
The time shown represents the elapsed time it took to complete the game. It measures the time from the start of the game until it finishes (either by a player winning or the game ending in a tie). This includes the time spent by both the player and the computer to make their moves.
By monitoring the time taken for each game, you can gain insights into the performance of the program. For example, you can assess whether increasing the max_depth parameter (which controls the depth of the minimax algorithm) significantly affects the time taken to make decisions.
This can help you strike a balance between the depth of search (which affects the strength of your AI) and the time required to make moves (which affects the responsiveness of your game).

TESTING THE TIME IT TOOK FOR COMPLETE EACH GAME UNDER DEPTH INCREASE

|  Depth   |Time it took(secs) |                  
|----------|-------------------|                     
|   4      |30.634153366088867 |                   
|   5      |45.92357277870178  | 
|   6      |96.68843507766724  | 
|   7      |420.4921679496765  | 
|   8      |1671.2840924263    | 

Conclusion- Whilst depth increased, the longer the game was, however it increased the accuracy of the computer's movememnts as there was more ways to win for the computer as it was placing down moves across and diagnal at the start of the game, instead of randomly placing the marks to block the player from winning. 
Will need to fix the algorithm so that even if depth is low, accuracy will be high for the computer's movement. 


Static Evaluation- To evalutes the board at max depth even if no-one has won, and increase the depth- but its slower, but more accurate
The two versions' approaches to handling the game tree's depth and scoring are where they diverge most. While the other code only delivers a score of 0 when the maximum depth is reached, the original method (Scenario 4) prioritises particular outcomes by adjusting the score based on depth.
The alternative method allows for a deeper search in the game tree by setting the max_depth to 8, which may lead to more precise board position estimations. 
But compared to the original code with a max depth of 4, it comes with increased computational complexity, which leads it to a slower performance. Scenario 4, may prioritize faster wins or slower losses based on depth, 
which could lead to quicker gameplay but potentially less accurate evaluations compared to the other code (Static_evaluation). In short, Scenario 4 offers faster gameplay with potentially less accurate evaluations, while the other code provides deeper searches for more accurate evaluations at the cost of slower performance.


Evaluation of Computer VS computer 
Advanatage- The implementation of Minimax Algorithm, the program correctly implements the minimax algorithm with alpha-beta pruning to determine the best move for the computer player, ensuring a challenging opponent for both computers.
Whilst providing a user-friendly interface, prompting the player to make moves and displaying the current state of the game board. Also includes error handling for invalid inputs, such as incorrect marker selection or move positions.
Disadvanatage- Theres limited board size, The code is hardcoded for a 5x5 game board. While it's functional, it lacks flexibility for changing the board size easily. There's limited customization as some parameters, such as the maximum search depth for the minimax algorithm, are hardcoded.
Adding options to customize these parameters would allow for greater control over the game's difficulty and behavior.
Overall:
The provided code is a well-implemented Tic-tac-toe game with a strong computer opponent (computer 2). While it could benefit from some enhancements for flexibility and user experience, it serves its primary purpose of providing an enjoyable gaming experience. 
With some additional features and customization options, it could be further improved to meet different users preferences and requirements.

TESTING COMPUTER 1 VS COMPUTER 2 IN TERMS OF WIN, LOOSE OR TIE

|Computer 1|Computer 2|                  |Computer 1 |Computer 2|
|----------|----------|                  |---------- |----------|     
|   Lose   |   Win    |                  |Wins=0     |Wins=10   |
|   Tie    |   Tie    |                  |Loses=10   |Loses=0   |
|   Tie    |   Tie    |                  |Ties=10    |Ties=10   |
|   Tie    |   Tie    |   
|   Lose   |   Win    |                   RESULTS- in a test game of 20, it is 50% computer 2 wins and ties but never looses, whilst theres a 50% computer 1 looses and ties. 
|   Tie    |   Tie    |                   
|   Tie    |   Tie    |
|   Tie    |   Tie    |
|   Lose   |   Win    |
|   Lose   |   Win    |
|   Lose   |   Win    |
|   Lose   |   Win    |
|   Tie    |   Tie    |
|   Tie    |   Tie    |
|   Lose   |   Win    |
|   Lose   |   Win    |
|   Tie    |   Tie    |
|   Tie    |   Tie    |
|   Lose   |   Win    |
|   Lose   |   Win    |

Conclusion from test results 
In the provided scenario where two computer players are playing against each other in a Tic-tac-toe game, and the result of 20 test games is as follows:
Computer 2 wins and ties 50% of the time but never loses.
Computer 1 loses 50% of the time and ties.
This suggests that there might be an imbalance or bias in the implemented game logic or strategy favoring one of the computer players over the other. However, it does mean that my Sceanrio 4 works in terms of player 1 will never win, and only computer wins/ties
Computer 1- Player   vs  Computer 2- Computer

There are a few possible reasons for this outcome:
Game Logic or Strategy- The implemented game logic or strategy favors Computer 2 over Computer 1. This could include factors such as how moves are evaluated, the depth of the search algorithm, how winning moves are detected, and whether there's randomness introduced in the decision-making process.
Evaluation Function- The evaluation function used in the minimax algorithm might be biased towards certain game states, leading one computer player to consistently make better moves than the other.
Randomness: Randomness introduced in the decision-making process, such as shuffling available moves, might affect the outcome of the game. Computer 2 benefits more from this randomness, then it could explain the observed results.

Possible way to solve this problem:
Could review the game logic and strategy implemented for both computer players. Evaluate the evaluation function used in the minimax algorithm to ensure it's unbiased.
Experiment with different depths of the search algorithm to find the optimal balance between performance and accuracy. Review the randomness introduced in the decision-making process and ensure it's applied fairly to both computer players.
Conducting further testing/analysis to identify any specific patterns or biases in the game's outcome and adjust the implementation accordingly.


Issues I've had when implementing tictactoe
. Scenario 4- The alpha beta pruning method was not implimented correctly therefore it was taking 5+ hours to make a move from either side of the player and computer
. Still having issues with the grid not having to move right when a marker is placed down
. Hard coded the program so Scenario 2, 3 and 4 only work effectively When the player chooses 'X'- doesn't matter if they go first or not, if you choose O, the program will let you win, and if you select yes to go first, the computer will make a move instead
. Also had big error in scenario 3- it was printing the computer movement twice in one turn, fixed it by modifying def the_computer_action so the computer only made one move
. Could not create a game tree for scenario 3 and 4- it would take too long to print out all the possible moves the player could have taken
. Sometimes the logs wouldn't show with computer vs computer- modified def main():, so game will print the current board state and the current player's turn at each step until a win or tie has been decided.
. Had issues with scenario 4 as the computer wasn't blocking the player when they tried to win diagnal from 1, 7, 13, 19, 25, other diagnals would be blocked but that sequence wasn't- modified def the_computer_action, so the computer will prioritize blocking the player's potential diagonal win before making its move.
. Had issues in scenario 4, as the computer was placing down its markers across, would block when the player is about to make a winning move- hence randomness was added to improve this error, so that the computer was actually trying to make a winning move, and not just block the player form winning. 
. Had issues with the label of who's turn it should be- so when it was the computer's turn to make a move- it would say the player's turn and vice verser. 
. When implimenting to calculate percentage- lots of trial and error to get the functions to print and to work at then end. 
. With computer vs computer- they were only printing out one solution for computer 2 to win- i had to introduce more variability in the program with additional win conditions and intoruce more diverse strategies
      Therefore randomness selection was added of the starting player 
      The computer players have been set to play agaisnt each other, their moves are determined by the min-max+alpha beta pruning
      Additional win conditions and tie conditions included to increase variability in game outcome 


Future Improvements
. Impliment a way to fix playing with O- as the code is not validating the exact same rules as it does for X, algorithm doesn’t correctly validate the rules for O- make it so it does. 



References/credits 
#REFERENCE- Python - Determine Tic-Tac-Toe winner. (n.d.). Stack Overflow. https://stackoverflow.com/questions/39922967/python-determine-tic-tac-toe-winner
#REFERENCE- Check tic tac toe. (n.d.). Gist. https://gist.github.com/soren667/112ffa4f515aef11eac50cc8fca45069
#REFERENCE FOR CHECKING THE DIAGONALS- S, H. V. (2024, February 21). Harshitha V S on LinkedIn: Tic tac toe def print_board(board): for row in board: print(". . .. https://www.linkedin.com/posts/harshitha-v-s-8abb782a1_tic-tac-toe-def-printboardboard-activity-7165927473644253185-QX4Z/
#REFERENCE TO MIN MAX ALGORITHM - Min Max Algorithm in Python - TAE. (n.d.). https://www.tutorialandexample.com/min-max-algorithm-in-python
#REFERENCE- Solved So I have made my tic tac toe game able to print work | Chegg.com. (n.d.). https://www.chegg.com/homework-help/questions-and-answers/made-tic-tac-toe-game-able-print-work-boards-5-spaces-however-unsure-ai-smart-enough-able--q110959210
#REFERENCE FOR TIMER- How do I get time of a Python program’s execution? (n.d.). Stack Overflow. https://stackoverflow.com/questions/1557571/how-do-i-get-time-of-a-python-programs-execution
#REFERENCE TO MEASURE TIME TAKEN - How to measure time taken between lines of code in python? (n.d.). Stack Overflow. https://stackoverflow.com/questions/14452145/how-to-measure-time-taken-between-lines-of-code-in-python
#REFERENCE- f-string with percent and fixed decimals? (n.d.). Stack Overflow. https://stackoverflow.com/questions/74557297/f-string-with-percent-and-fixed-decimals
#REFERENCE- How can I create a function to calculate the win percentage of a game as you play more games? (n.d.). Stack Overflow. https://stackoverflow.com/questions/68497601/how-can-i-create-a-function-to-calculate-the-win-percentage-of-a-game-as-you-pla


VIDEO LINK- https://youtu.be/GszoMC_1i2c