import random, sys, time 

try:
    import bext
except ImportError:
    print("This programs requires a library that is not there, install it!!!")
    sys.exit()

#set up the constants
WIDTH = 79
HEIGHT = 22

TREE = 'A'
FIRE = 'W'
EMPTY = ' '

INITIAL_TREE_DENSITY = 0.20
GROW_CHANCE = 0.01
FIRE_CHANCE = 0.01

PAUSE_LENGTH  = 0.5

def main():
    forest = createNewForest()
    bext.clear()

    while True:
        displayForest(forest)

        #Run a single simulation step
        nextForest = {'width': forest['width'], 'height': forest['height']}

        for x in range(forest['width']):
            for y in range(forest['height']):
                if (x,y) in nextForest:
                    #if we already set nextForest[(x,y)] on a previous iteration, just do nothing here:
                    continue

                if((forest[(x,y)] == EMPTY) and (random.random() <= GROW_CHANCE)):
                    #Grow tree in this empty space
                    nextForest[(x,y)] = TREE
                elif((forest[(x,y)] == TREE) and (random.random() <= FIRE_CHANCE)):
                    #ligthning sets this tree on fire.
                    nextForest[(x,y)] = FIRE
                elif forest[(x,y)] == FIRE:
                    #This tree is currently burning
                    #Loop throught al lthe neighboring spaces:
                    for ix in range(-1,2):
                        for iy in range(-1,2):
                            #Fire spreads to neighboring trees:
                            if forest.get((x + ix, y+iy)) == TREE:
                                nextForest[(x + ix, y+iy)] = FIRE
                    #The tree has burned down now, so erate it:
                    nextForest[(x,y)] = EMPTY
                else:
                    #Just copy the existing object:
                    nextForest[(x,y)] = forest[(x,y)]
        forest = nextForest

        time.sleep(PAUSE_LENGTH)

def createNewForest():
    """Return a dictionary for a new forest data structure."""
    forest = {'width': WIDTH, 'height': HEIGHT}
    for x in range(WIDTH):
        for y in range(HEIGHT):
            if (random.random()* 100) <= INITIAL_TREE_DENSITY:
                forest[(x,y)] = TREE #Start a tree
            else:
                forest[(x,y)] = EMPTY #Start an empty space
    return forest

def displayForest(forest):
    """Display the forest data structure on the screen"""
    bext.goto(0,0)
    for y in range(forest['height']):
        for x in range(forest['width']):
            if forest[(x,y)] == TREE:
                bext.fg('green')
                print(TREE, end='')
            elif forest[(x,y)]== FIRE:
                bext.fg('red')
                print(FIRE, end='')
            elif forest[(x,y)] == EMPTY:
                print(EMPTY, end='')
        print()
    bext.fg('reset') #Use the default font color
    print('Grow change: {}% '.format(GROW_CHANCE * 100), end='')
    print('Ligthning change: {}%  '.format(FIRE_CHANCE * 100),end='')
    print('Press Ctrl-c to quit')

#If this program was run (instead of improted), run the game:
if __name__== '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()
