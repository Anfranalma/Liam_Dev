import copy
import random
import sys

EMPTY_SPACE = '.'
GRID_LENGTH = 9
BOX_LENGTH = 3
FULL_GRID_SIZE = GRID_LENGTH * GRID_LENGTH

class SudokuGrid:
    def __init__(self, originalSetup):
        self.originalSetup = originalSetup
        self.grid = {}
        self.resetGrid()
        self.moves = [] 

    def resetGrid(self):
        """Reset the grid state to the original setup."""
        for x in range(GRID_LENGTH):
            for y in range(GRID_LENGTH):
                self.grid[(x, y)] = EMPTY_SPACE

        assert len(self.originalSetup) == FULL_GRID_SIZE
        i = 0
        for y in range(GRID_LENGTH):
            for x in range(GRID_LENGTH):
                self.grid[(x, y)] = self.originalSetup[i]
                i += 1

    def makeMove(self, column, row, number):
        """Place a number in the grid."""
        x = 'ABCDEFGHI'.find(column)
        y = int(row) - 1

        if self.originalSetup[y * GRID_LENGTH + x] != EMPTY_SPACE:
            return False

        self.grid[(x, y)] = number
        self.moves.append(copy.copy(self.grid))
        return True

    def undo(self):
        if self.moves:
            self.moves.pop()
            self.grid = copy.copy(self.moves[-1]) if self.moves else self.resetGrid()

    def display(self):
        """Display the current state of the grid with colored column and row names."""
        RED = "\033[91m"
        RESET = "\033[0m"

        print(f"   {RED}A B C   D E F   G H I{RESET}")  # Column labels in red

        for y in range(GRID_LENGTH):
            if y in [3, 6]:  # Print horizontal separator after 3rd & 6th rows
                print("   ------+-------+------")
            
            for x in range(GRID_LENGTH):
                if x == 0:
                    print(f"{RED}{str(y + 1)}{RESET} ", end="")  # Row numbers in red

                print(self.grid[(x, y)] + " ", end="")

                if x in [2, 5]:  # Print vertical separator after 3rd & 6th columns
                    print("| ", end="")

            print()  # Move to the next line



    def _isCompleteSetOfNumbers(self, numbers):
        """Check if numbers contain digits 1 to 9."""
        return sorted(numbers) == [str(n) for n in range(1, 10)]

    def isSolved(self):
        """Check if the grid is solved."""
        for row in range(GRID_LENGTH):
            rowNumbers = [self.grid[(x, row)] for x in range(GRID_LENGTH)]
            if not self._isCompleteSetOfNumbers(rowNumbers):
                return False

        for col in range(GRID_LENGTH):
            colNumbers = [self.grid[(col, y)] for y in range(GRID_LENGTH)]
            if not self._isCompleteSetOfNumbers(colNumbers):
                return False

        for boxx in (0, 3, 6):
            for boxy in (0, 3, 6):
                boxNumbers = [
                    self.grid[(boxx + x, boxy + y)]
                    for x in range(BOX_LENGTH)
                    for y in range(BOX_LENGTH)
                ]
                if not self._isCompleteSetOfNumbers(boxNumbers):
                    return False

        return True

print("Sudoku, created by myself")

with open('sudokupuzzle.txt', 'r') as puzzleFile:
    puzzles = [line.strip() for line in puzzleFile.readlines()]

grid = SudokuGrid(random.choice(puzzles))

while True:
    grid.display()

    if grid.isSolved():
        print('Congratulations, you have solved the puzzle!')
        sys.exit()

    action = input('Enter a move (e.g., B4 9) or command (RESET, NEW, UNDO, ORIGINAL, QUIT): ').upper().strip()

    if action.startswith('R'):
        grid.resetGrid()
    elif action.startswith('N'):
        grid = SudokuGrid(random.choice(puzzles))
    elif action.startswith('U'):
        grid.undo()
    elif action.startswith('Q'):
        print('Thanks for playing!')
        sys.exit()
    elif len(action.split()) == 2:
        space, number = action.split()
        column, row = space[0], space[1:]
        if grid.makeMove(column, row, number):
            continue
