import copy, random, sys, time

#Setup the constants
WIDTH = 79 #The width of the screen
HEIGHT = 20 #The height of the screen

ALIVE = 'O'
DEAD = ' ' #This character represents a dead cell

#The cells and nextCells are dictionaries for the state of the game.
#Their keys are (x,y) tuples and their values are one of the ALIVE   
#or DEAD values.

nextCells = {}

#Put random dead and alive cells into nextCells.
for x in range(WIDTH):#loop or every possible column
    for y in range(HEIGHT):#loop or every possible row
        # 50/50 chance of a dead cell or alive cell
        if random.randint(0,1) == 0:
            nextCells[(x,y)] = ALIVE
        else:
            nextCells[(x,y)] = DEAD
    
while True:
    #Each iteration of this loop is a step of the simulation 
    #print('\n'*50) #Separate each steap with new lines
    cells = copy.deepcopy(nextCells) #Make a copy of the nextCells dictionary

    #print cells on the screen
    for y in range(HEIGHT):
        for x in range(WIDTH):
            print(cells[(x,y)], end=' ')
        print()
    print('Press Ctrl-C to quit.')

    #Calculate the next stes's cells based on current step's cells:
    for x in range(WIDTH):
        for y in range(HEIGHT):
            #Count the number of alive neighbors
            left = (x -1) % WIDTH
            right = (x +1) % WIDTH
            above = (y -1) % HEIGHT
            below = (y +1) % HEIGHT

            #Coun the number of living neighbors
            numNeighbors = 0 
            if cells[(left,above)] == ALIVE:
                numNeighbors += 1 #Top left neighbot is alive
            if cells[(x,above)] == ALIVE:
                numNeighbors += 1 #Top neighbor is alive
            if cells[(right,above)] == ALIVE:
                numNeighbors += 1 #Top right neighbor is alive
            if cells[(left,y)] == ALIVE:
                numNeighbors += 1 #Left neighbor is alive
            if cells[(right,y)] == ALIVE:
                numNeighbors += 1 #Right neighbor is alive
            if cells[(left,below)] == ALIVE:
                numNeighbors += 1 #Bottom left neighbor is alive
            if cells[(x,below)] == ALIVE:
                numNeighbors += 1 #Bottom neighbor is alive
            if cells[(right,below)] == ALIVE:
                numNeighbors += 1 #Bottom right neighbor is alive

            #Set cell based on Conways's Game of Life rules:
            if cells[(x,y)] == ALIVE and (numNeighbors == 2 or numNeighbors == 3):
                        nextCells[(x,y)] = ALIVE
            elif cells[(x,y)] == DEAD and numNeighbors == 3:
                #Dead cells with 3 neighbors become alive
                nextCells[(x,y)] = ALIVE
            else:
                #Everythin else dies or stays dead:
                nextCells[(x,y)] = DEAD

    try:
        time.sleep(1) #Sleep for 1 seconds
    except KeyboardInterrupt:
        print("Conways Game of life")
        print('By myself')
        sys.exit()