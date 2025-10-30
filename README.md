## Tic Tac Toe

Write a simple rule/knowledge-based AI to play tic-tac-toe. All you need to do is give me a single function called play(). Play will recieve a single array of strings of length 9 that contains either an x, an o or an empty string ''. The mapping of the board to the array is as follows:

```bash
|0|1|2|
|3|4|5|
|6|7|8|
```

So an array like ['', 'x', 'x', 'o', '', '', '', '', ''] maps to a board that looks like so:

```bash
| |X|X|
|O| | |
| | | |
```

It also means that it is O's turn to play.

Your play() method will receive this argument and must return a single number (from 0 to 8) representing the next square to be filled with either an X or an O. Of course, it should be obvious which one should come next.

Remember:

- The first move is an X
- You can only place on vacant squares
- Placing on an already occupied square is illegal
- An illegal move will result in a loss
- The winner is the first to line up Os or Xs horizontally, vertically or diagonally

An example of a play() function:

```python
def play(board):
    # Write your code here
    if not ('x' in board or 'o' in board):
        return 4
    return 3
```

## My approach

1. **Board Management**

   - Board represented as a list of 9 elements
   - Each position contains 'x', 'o', or ' ' (empty space)

2. **Player Selection**

   - Allows user to choose between 'X' and 'O'
   - AI takes the opposite symbol

3. **AI Strategy (Prioritized)**

   1. Win if possible
   2. Block opponent's winning move
   3. Create a fork (two possible winning moves)
   4. Block opponent's fork
   5. Take center if available
   6. Take opposite corner of opponent's move
   7. Take any empty corner
   8. Take any empty side

4. **Helper Functions**
   - `get_current_player()`: Determines whose turn it is
   - `is_winner()`: Checks if a player has won
   - `is_board_full()`: Checks for draw condition
   - `draw_board()`: Displays the current game state
