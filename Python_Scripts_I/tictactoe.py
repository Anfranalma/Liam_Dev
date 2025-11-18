ALL_SPACES = ['1','2','3','4','5','6','7','8','9']
X, O , BLANK = 'X','O', ' ' #Constants for string values

def main():
    print('Welcom to Tic-Tac-Toe!')
    gameBoard = getBlankBoard() #Create a TTT board dictionary
    currentPlayer, nextPlayer = X, 0 # X goes first, o goes next

    while True:
        #Display the board on the screen
        print(getBoardStr(gameBoard))
        #Keep asking the player until they enter a number 1-9:
        move = None
        while not isValidSpace(gameBoard, move):
            print('What is {}\'s move? (1-9)'.format(currentPlayer))
            move= input('> ')
        updateBoard(gameBoard, move, currentPlayer) #Make a move

        #Check if the game is over
        if isWinner(gameBoard, currentPlayer):
            print(getBoardStr(gameBoard))
            print(currentPlayer + ' has  won the game!')
            break
        elif isBoardFull(gameBoard):
            print(getBoardStr(gameBoard))
            print('The game is a tie!')
            break
        # Switch turns to the next player:
        currentPlayer, nextPlayer = nextPlayer, currentPlayer
    print('Thanks for playing!')

def getBlankBoard():
    """Create a new, blank tic-tac-toe board."""
    board={}
    for space in ALL_SPACES:
        board[space] = BLANK
    return board

def getBoardStr(board):
    return '''
        {}|{}|{}  1 2 3
        -+-+-
        {}|{}|{}  4 5 6
        -+-+-
        {}|{}|{}  7 8 9'''.format(board['1'], board['2'], board['3'], 
                                  board['4'], board['5'], board['6'], 
                                  board['7'], board['8'], board['9'])

def isValidSpace(board, space):
    '''Return True if the space on the board is a valid space number
    and the space is blank.'''
    return space in ALL_SPACES and board[space] == BLANK

def isWinner(board, player):
    '''Return True if player is a winner on this TTTBoard'''

    #Shorter variable names used here for readability:
    b, p = board, player
    #Check for 3 marks across 3 rows, 3 columns, and 2 diagonals
    return((b['1'] == b['2'] == b['3'] == p ) or #Across top
            (b['4'] == b['5'] == b['6'] == p ) or #Across middle
            (b['7'] == b['8'] == b['9'] == p ) or #Across bottom
            (b['1'] == b['4'] == b['7'] == p ) or #down Left
            (b['2'] == b['5'] == b['8'] == p ) or #down middle
            (b['3'] == b['6'] == b['9'] == p ) or #down Right
            (b['1'] == b['5'] == b['9'] == p ) or #Diagonal
            (b['3'] == b['5'] == b['7'] == p )) #diagonal
    
def isBoardFull(board):
    '''Return True if every space on the board has been taken'''
    for space in ALL_SPACES:
        if board[space] == BLANK:
            return False #If any space is blank return false
    return True # No spaces are blank, so rturn True
    
def updateBoard(board, space, mark):
    '''Set the space on the board to mar'''
    board[space] = mark

if __name__ == '__main__':
    main()