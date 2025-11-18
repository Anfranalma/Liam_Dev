import random, sys, time  

try:
    import bext 
except ImportError:
    print('Library is not there, install it')
    sys.exit()

PAUSE_LENGTH = 0.2
WIDE_FALL_CHANCE = 50

SCREEN_WIDTH = 79
SCREEN_HEIGHT = 25
X = 0
Y = 1
SAND = chr(9617)
WALL = chr(9608)

#Set up the walls of the hourglass:
HOURGLASS = set()
for i in range(18,37):
    HOURGLASS.add((i,1))
    HOURGLASS.add((i,23))
for i in range(1,5):
    HOURGLASS.add((18,i))
    HOURGLASS.add((36,i))
    HOURGLASS.add ((18, i+19))
    HOURGLASS.add((36, i+19))
for i in range(8):
    HOURGLASS.add((19+i,5+i))
    HOURGLASS.add((35-i,5+i))
    HOURGLASS.add((25-i,13+i))
    HOURGLASS.add((29+i,13+i))

INITIAL_SAND = set()
for y in range(8):
    for x in range(19 + y, 36 - y):
        INITIAL_SAND.add((x,y+4))

def main():
    bext.fg('yellow')
    bext.clear()

    bext.goto(0,0)
    print('Ctrl+C to quit',end='')
    
    for wall in HOURGLASS:
        bext.goto(wall[X], wall[Y])
        print(WALL, end='')

    while True:
        allSand = list(INITIAL_SAND)

        for sand in allSand:
            bext.goto(sand[X], sand[Y])
            print(SAND,end='')

        runHourglassSimulation(allSand)

def runHourglassSimulation(allSand):
    '''Keep running the sand falling simulation until the sand stops moving'''
    while True:
        random.shuffle(allSand)

        sandMoveOnThisStep = False
        for i, sand in enumerate(allSand):
            if sand[Y] == SCREEN_HEIGHT -1:
                continue

            #if nothing is under this sand, move it down:
            noSandBelow = (sand[X], sand[Y]+1) not in allSand
            noWallBelow = (sand[X], sand[Y]+1) not in HOURGLASS
            canFallDown = noSandBelow and noWallBelow

            if canFallDown:
                bext.goto(sand[X], sand[Y])
                print('',end='')
                bext.goto(sand[X],sand[Y]+1)
                print(SAND,end='')

                allSand[i] = (sand[X], sand[Y] +1)
                sandMovedOnThisStep = True
            else:
                #Check fi the sand can fall to the left:
                belowLeft = (sand[X]-1, sand[Y] +1)
                noSandBelowLeft = belowLeft not in allSand
                noWallBelowLeft = belowLeft not in HOURGLASS
                left = (sand[X]-1, sand[Y])
                noWallLeft = left not in HOURGLASS
                notOnLeftEdge = sand[X] > 0
                canFallLeft = (noSandBelowLeft and noWallBelowLeft and noWallLeft and notOnLeftEdge)

                #Check if the sand can fall to the right:
                belowRight = (sand[X]+1, sand[Y] +1)
                noSandBelowRight = belowRight not in allSand
                noWallBelowRight = belowRight not in HOURGLASS
                right = (sand[X]+1, sand[Y])
                noWallRight = right not in HOURGLASS
                notOnRightEdge = sand[X] < SCREEN_WIDTH - 1
                canFallRight = (noSandBelowRight and noWallBelowRight and noWallRight and notOnRightEdge)

                #Set the falling direction:
                fallingDirection = None
                if canFallLeft and not canFallRight:
                    fallingDirection = -1 #set the sand to fall left
                elif not canFallLeft and canFallRight:
                    fallingDirection = 1
                elif canFallLeft and canFallRight:
                    #Both are possible, so randomly set it:
                    fallingDirection = random.choice((-1,1))

                #Check if the sand can "far " fall 2 spaces to
                # the left or right instead of just one spacE:
                if random.random()*100 <= WIDE_FALL_CHANCE:
                    belowTwoLeft = (sand[X] -2, sand[Y]+1)
                    noSandBelowTwoLeft = belowTwoLeft not in allSand
                    noWallBelowTwoLeft = belowTwoLeft not in HOURGLASS
                    notOnSecondToLeftEdge = sand[X] > 1
                    canFallTwoLeft = (noSandBelowTwoLeft and noWallBelowTwoLeft and notOnSecondToLeftEdge)

                    belowTwoRight = (sand[X] +2, sand[Y]+1)
                    noSandBelowTwoRight = belowTwoRight not in allSand
                    noWallBelowTwoRight = belowTwoRight not in HOURGLASS
                    notOnSecondToRightEdge = sand[X] < SCREEN_WIDTH - 2
                    canFallTwoRight = (canFallRight and noSandBelowTwoRight and noWallBelowTwoRight and notOnSecondToRightEdge)

                    if canFallTwoLeft and not canFallTwoRight:
                        fallingDirection = -2
                    elif not canFallTwoLeft and canFallTwoRight:
                        fallingDirection = 2
                    elif canFallTwoLeft and canFallTwoRight:
                        fallingDirection = random.choice((-2,2))

                if fallingDirection == None:
                    #This sand can't fall, so move on.
                    continue
                #Draw the sand its new position:
                bext.goto(sand[X], sand[Y])
                print('',end='')
                bext.goto(sand[X] + fallingDirection, sand[Y]+1)
                print(SAND,end='')

                #Move the grain of sand to tis new position
                allSand[i] = (sand[X] + fallingDirection, sand[Y]+1)
                sandMovedOnThisStep = True

            sys.stdout.flush()
            time.sleep(PAUSE_LENGTH) #Pause after this

            #If no sand has moved on this step, reset the hourglass:
            if not sandMovedOnThisStep:
                time.sleep(2)
                #Erase all of the sand:
                for sand in allSand:
                    bext.goto(sand[X], sand[Y])
                    print('',end='')
                break

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()
        
