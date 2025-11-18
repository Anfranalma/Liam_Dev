"""Twenty Forty Eight, copy from 2048 games created by Gabriele Cirulli"""

import random
import sys

BLANK = ''

def main():
    print('''2048 created by myself''')
    
    gameBoard = getNewBoard()
    
    while True:
        drawBoard(gameBoard)
        print('Score:', getScore(gameBoard))
        playerMove = askForPlayerMove()
        gameBoard = makeMove(gameBoard, playerMove)
        addTwoToBoard(gameBoard)
        
        if isFull(gameBoard):
            drawBoard(gameBoard)
            print('Game Over - Thanks for playing')
            sys.exit()
            
def getNewBoard():
    '''Return the data structure that represents the board'''
    
    newBoard = {}
    for x in range(4):
        for y in range(4):
            newBoard[(x, y)] = BLANK
            
    # Pick 2 random spaces for the 2 starting 2s:
    startingTwoPlaced = 0
    while startingTwoPlaced < 2:
        randomSpace = (random.randint(0, 3), random.randint(0, 3))
        if newBoard[randomSpace] == BLANK:
            newBoard[randomSpace] = 2
            startingTwoPlaced += 1
            
    return newBoard
    
def drawBoard(board):
    '''Draw the board data structure on the screen'''
    
    labels = []
    for y in range(4):
        for x in range(4):
            tile = board[(x, y)]
            labelForThisTile = str(tile).center(5)
            labels.append(labelForThisTile)
            
    print("""
+-----+-----+-----+-----+
|     |     |     |     |
|{}|{}|{}|{}|
|     |     |     |     |
+-----+-----+-----+-----+
|     |     |     |     |
|{}|{}|{}|{}|
|     |     |     |     |
+-----+-----+-----+-----+
|     |     |     |     |
|{}|{}|{}|{}|
|     |     |     |     |
+-----+-----+-----+-----+
|     |     |     |     |
|{}|{}|{}|{}|
|     |     |     |     |
+-----+-----+-----+-----+
""".format(*labels))
    
def getScore(board):
    """Returns the sum of all the tiles on the board data structure"""
    score = 0
    for x in range(4):
        for y in range(4):
            if board[(x, y)] != BLANK:
                score += board[(x, y)]
    return score

def combineTilesInColumn(column):
    """The column is a list of 4 tiles. Index 0 is the bottom of the column."""
    combinedTiles = []
    for tile in column:
        if tile != BLANK:
            combinedTiles.append(tile)
    while len(combinedTiles) < 4:
        combinedTiles.append(BLANK)
    for i in range(3):
        if combinedTiles[i] == combinedTiles[i+1]:
            combinedTiles[i] *= 2
            for aboveIndex in range(i+1, 3):
                combinedTiles[aboveIndex] = combinedTiles[aboveIndex+1]
            combinedTiles[3] = BLANK
    return combinedTiles

def makeMove(board, move):
    """Carries out the move on the board"""
    if move == 'W':
        allColumnsSpaces = [
            [(0, 3), (0, 2), (0, 1), (0, 0)],
            [(1, 3), (1, 2), (1, 1), (1, 0)],
            [(2, 3), (2, 2), (2, 1), (2, 0)],
            [(3, 3), (3, 2), (3, 1), (3, 0)]
        ]
    elif move == 'A':
        allColumnsSpaces = [
            [(0, 0), (1, 0), (2, 0), (3, 0)],
            [(0, 1), (1, 1), (2, 1), (3, 1)],
            [(0, 2), (1, 2), (2, 2), (3, 2)],
            [(0, 3), (1, 3), (2, 3), (3, 3)]
        ]
    elif move == 'S':
        allColumnsSpaces = [
            [(0, 0), (0, 1), (0, 2), (0, 3)],
            [(1, 0), (1, 1), (1, 2), (1, 3)],
            [(2, 0), (2, 1), (2, 2), (2, 3)],
            [(3, 0), (3, 1), (3, 2), (3, 3)]
        ]
    elif move == 'D':
        allColumnsSpaces = [
            [(3, 0), (2, 0), (1, 0), (0, 0)],
            [(3, 1), (2, 1), (1, 1), (0, 1)],
            [(3, 2), (2, 2), (1, 2), (0, 2)],
            [(3, 3), (2, 3), (1, 3), (0, 3)]
        ]
    
    boardAfterMove = {}
    for columnSpaces in allColumnsSpaces:
        column = [board[columnSpaces[0]], board[columnSpaces[1]],
                  board[columnSpaces[2]], board[columnSpaces[3]]]
        combined = combineTilesInColumn(column)
        for i in range(4):
            boardAfterMove[columnSpaces[i]] = combined[i]
    return boardAfterMove

def askForPlayerMove():
    '''Asks the player for the direction of their next move (or Quit)'''
    while True:
        move = input('> ').upper()
        if move == 'Q':
            print('Thanks for playing')
            sys.exit()
        if move in ('W', 'A', 'S', 'D'):
            return move
        print('Invalid move. Try again (W, A, S, D or Q to quit)')
            
def addTwoToBoard(board):
    '''Add a new 2 tile randomly to the board.'''
    while True:
        x, y = random.randint(0, 3), random.randint(0, 3)
        if board[(x, y)] == BLANK:
            board[(x, y)] = 2
            return

def isFull(board):
    '''Return True if the board data structure has no blanks.'''
    for x in range(4):
        for y in range(4):
            if board[(x, y)] == BLANK:
                return False
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()