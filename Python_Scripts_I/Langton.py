import copy, random, sys, time 

try: 
    import bext
except ImportError:
    print('Best is not there yet, install it first')
    sys.exit()

#set up the constants
WIDTH, HEIGHT = bext.size()
#we cannot print to the last colum on windows without it adding a 
#new line automatically, so reduce the width by one:
WIDTH -=1
HEIGHT -=1 #Adjut for add the quit messge at the bottom

NUMER_OF_ANTS = 10
PAUSE_AMOUNT = 0.1

#try to change this part to make the ants look differnt
ANT_UP='^'
ANT_DOWN='v'
ANT_LEFT = '<'
ANT_RIGHT = '>'

ANT_COLOR = 'red'
BLACK_TILE = 'black'
WHITE_TILE = 'white'

NORTH = 'north'
SOUTH = 'south'
EAST = 'east'
WEST = 'west'

def main():
    bext.fg(ANT_COLOR)
    bext.bg(WHITE_TILE)
    bext.clear()

    #create a new board data structure
    board = {'width': WIDTH, 'height':HEIGHT}

    ants = []
    for i in range(NUMBER_OF_ANTS):
        ant = {
            'x': random.randint(0, WIDTH-1),
            'y': random.randint(0, HEIGHT-1),
            'direction': random.choice([NORTH, SOUTH, EAST, WEST])
        }
        ants.append(ant)

    #Keep trakc of which tiles have changes and need to be redran on
    #the screen:
    changesTiles = []

    while True:
        displayBoard(board, ants, changesTiles)
        changesTiles = []

    #nextBaord is what the board will look like on the next step in
    # the simulation Start with a copy of the current step's board:
    nextBoard = copy.deepcopy(board)