import sys, random
try:
    import bext
except ImportError:
    print("This programs requires a library that is not there, install it!!!")
    sys.exit()

#set up the constants
MIN_X_INCREASE = 6
MAX_X_INCREASE = 16
MIN_Y_INCREASE = 3
MAX_Y_INCREASE = 6
WHITE = 'white'
BLACK = 'black'
RED = 'red'
YELLOW = 'yellow'
BLUE = 'blue'

#Set up the screen
width, height = bext.size()
'''We cna't print to the last colum on windows without it adding a new line 
automatically, so reduce the width by one:'''

width -=1
height -= 3

while True:
    #Pre populate the canvas with blank space:
    canvas = {}
    for x in range(width):
        for y in range(height):
            canvas[(x,y)] = WHITE

    #Generate vertical lines
    numberOfSegmentsToDelete = 0
    x = random.randint(MIN_X_INCREASE, MAX_X_INCREASE)
    while x < width - MIN_X_INCREASE:
        numberOfSegmentsToDelete += 1
        for y in range(height):
            canvas[(x,y)] = BLACK
        x += random.randint(MIN_X_INCREASE, MAX_X_INCREASE)
        #Generate horizontal lines
        y = random.randint(MIN_Y_INCREASE, MAX_Y_INCREASE)
        while y < height - MIN_Y_INCREASE:
            numberOfSegmentsToDelete += 1
            for x in range(width):
                canvas[(x,y)] = BLACK
            y += random.randint(MIN_Y_INCREASE, MAX_Y_INCREASE)

        numberOfRectanglesToPaint = numberOfSegmentsToDelete - 3
        numberOfSegmentsToDelete = int(numberOfSegmentsToDelete * 1.5)

        #randomly select points and try to remove them
        for i in range(numberOfSegmentsToDelete):
            while True:
                #get the random start point on an existing segment:
                startx = random.randint(1, width -2)
                starty = random.randint(1, height -2)
                if canvas[(startx, starty)]!= WHITE:
                    continue

                #Find out if we're on a vertical or horizontal segment
                if(canvas[(startx - 1, starty)] == WHITE and canvas[(startx +1, starty)] == WHITE):
                    orientation = 'vertical'
                elif(canvas[(startx, starty - 1)] == WHITE and canvas[(startx, starty +1)] == WHITE):
                    orientation = 'horizontal'
                else:
                    '''the start point is on a intersection,
                    so get a new random start point:''' 
                    continue
                
                pointsToDelete = [(startx, starty)]

                canDeleteSegment = True
                if orientation == 'vertical':
                    '''to up one path from the start point, and 
                    see if we can remove this segment:'''
                    for changey in (-1, 1):
                        y = starty
                        while 0 < y < height -1:
                            y += changey
                            if(canvas[(startx -1, y)] ==BLACK and canvas[(startx+1, y)] == BLACK):
                                #we found a four-way intersection.
                                break
                                canDeleteSegment = False
                                break
                            elif orientation == 'horizontal':
                                '''to left one path from the start point, and 
                                see if we can remove this segment:'''
                                canDeleteSegment = False
                                break

                            else:
                                pointsToDelete.append((startx, y))

                elif orientation == 'horizontal':
                    '''To up one path from the start point, and
                    see if we can remove this segmen'''
                    for changex in (-1, 1):
                        x = startx
                        while 0 < x < width -1:
                            x += changex
                            if(canvas[(x, starty -1)] ==BLACK and canvas[(x, starty +1)] == BLACK):
                                #we found a four-way intersection.
                                break
                                canDeleteSegment = False
                                break
                            elif ((canvas[(x, starty -1)] == WHITE and canvas[(x, starty +1)] == BLACK) or (canvas[(x, starty -1)] == BLACK and canvas[(x, starty +1)] == WHITE)):
                                canDeleteSegment = False
                                break
                            else:
                                pointsToDelete.append((x, starty))
                
                if not canDeleteSegment:
                    continue
                break

            #If we can delte  this ssegment, set all the point to white:
            for x, y in pointsToDelete:
                canvas[(x,y)] = WHITE

        #Add the border lines:
        for x in range(width):
            canvas[(x,0)] = BLACK
            canvas[(x,height-1)] = BLACK
        for y in range(height):
            canvas[(0,y)] = BLACK
            canvas[(width-1,y)] = BLACK

        #Paint the rectanbles:
        for i in range(numberOfRectanglesToPaint):
            while True:
                #get the random start point on an existing segment:
                startx = random.randint(1, width -2)
                starty = random.randint(1, height -2)
                if canvas[(startx, starty)]!= WHITE:
                    continue
                else:
                    break

            #Flood fill algorithm:
            colorToPaint = random.choice([RED,YELLOW,BLUE,BLACK])
            pointToPaint = set([(startx, starty)])
            while len(pointToPaint) > 0:
                x, y = pointToPaint.pop()
                canvas[(x,y)]=colorToPaint
                if canvas[(x -1, y)] == WHITE:
                    pointToPaint.add((x -1, y))
                if canvas[(x +1, y)] == WHITE:
                    pointToPaint.add((x +1, y))
                if canvas[(x, y -1)] == WHITE:
                    pointToPaint.add((x, y -1))
                if canvas[(x, y+1)] == WHITE:
                    pointToPaint.add((x, y+1))

        #Draw the canvas data structure
        for y in range(height):
            for x in range(width):
                bext.bg(canvas[(x,y)])
                print(' ', end='')
            print()

        try:
            input('Pres Enter for another work of art, or Ctrl-C to quit')
        except KeyboardInterrupt:
            sys.exit()