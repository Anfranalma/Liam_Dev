import shutil, sys
#set up the constant for line characters:

UP_DOWN_CHAR= chr(9474) # Character 9474 is '|'
LEFT_RIGHT_CHAR= chr(9472)
DOWN_RIGHT_CHAR= chr(9484)
DOWN_LEFT_CHAR= chr(9488)
UP_RIGHT_CHAR= chr(9492)
UP_LEFT_CHAR= chr(9496)
UP_DOWN_RIGHT_CHAR= chr(9500)
UP_DOWN_LEFT_CHAR= chr(508)
DOWN_LEFT_RIGHT_CHAR= chr(9516)
UP_LEFT_RIGHT_CHAR= chr(9524)
CROSS_CHAR= chr(9532)

#Get the size of the terminal windows
CANVAS_WIDTH, CANVAS_HEIGHT = shutil.get_terminal_size()

'''
We can't print to the last colum on windows withou it adding a 
new line automatically. so, recude the widht by one:
'''

CANVAS_WIDTH -=1

#leave room at the bottom few rows for the command info lines.
CANVAS_HEIGHT -=5

'''The key for canvas will be (x,y) integer tuples for the coordinate, and the value is a set fo letters, W,S,A,D, that tell
what kind of line should be drawn.'''

canvas = {}
cursorX =0
cursorY = 0

def getCanvasString(canvasData, cx, cy):
    canvasStr = ''

    for rowNum in range(CANVAS_HEIGHT):
        for columnNum in range(CANVAS_WIDTH):
            if columnNum == cx and rowNum == cy:
                canvasStr += '#'
                continue

            cell = canvasData.get((columnNum,rowNum))
            if cell in (set(['W','S']), set(['W']),set(['S'])):
                canvasStr += UP_DOWN_CHAR
            elif cell in (set(['A','D']), set(['A']),set(['D'])):
                canvasStr += LEFT_RIGHT_CHAR
            elif cell == set(['S','D']):
                canvasStr += DOWN_RIGHT_CHAR
            elif cell == set(['A','S']):
                canvasStr += DOWN_LEFT_CHAR
            elif cell == set(['W','D']):
                canvasStr += UP_RIGHT_CHAR
            elif cell == set(['W','A']):
                canvasStr += UP_LEFT_CHAR
            elif cell == set(['W','S','D']):
                canvasStr += UP_DOWN_RIGHT_CHAR
            elif cell == set(['W','S','A']):
                canvasStr += UP_DOWN_LEFT_CHAR
            elif cell == set(['A','S','D']):
                canvasStr += DOWN_LEFT_RIGHT_CHAR
            elif cell == set(['A','S','D']):
                canvasStr += UP_LEFT_RIGHT_CHAR
            elif cell == set(['W','A','S','D']):
                canvasStr += CROSS_CHAR
            elif cell == None:
                canvasStr += ' '
        canvasStr += '\n' #Add a newline at the end of each row.
    return canvasStr

moves = []
while True: #main programm loop
    #Draw the lines based on the data in canvas:
    print(getCanvasString(canvas, cursorX, cursorY))

    print('WASD keys to move, H for help, C to clear, '+'F to save, or QUIT to quit')
    response = input('> ').upper()

    if response == 'QUIT':
        print('Thanks for playing!')
        sys.exit() #quit the program.
    elif response == 'H':
        print('Enter W, A, S, and D characters to move the cursor and')
        print('draw a line behind it as it moves. For example, ddd')
        print('draw a line going right and sssdddwwwaaa draws a box.')
        print()
        print('You can save your drawing to a text file by enterfing F.')
        input('Press Enter to return to the proggram...')
        continue
    elif response == 'C':
        canvas = {} #Erase the canvas data
        moves.append('C') #Move
    elif response == 'F':
        #Save the canvas string to a text file:
        try:
            print('Enter filename to save to: ')
            filename = input('> ')

            #Make sure the filename ends with .txt:
            if not filename.endswith('.txt'):
                filename += '.txt'

            with open(filename, 'w', encoding = 'utf-8') as file:
                file.write(''.join(moves)+ '\n')
                file.write(getCanvasString(canvas, None, None))
        except:
            print('ERROR: Could not save file.')

    for command in response:
        if command not in ('W','S','D','A'):
                continue
        moves.append(command)

        #The first line we add needs to form a full line:
        if canvas == {}:
            if command in ('W','S'):
                #Make the first line a horizontal one:
                canvas[(cursorX,cursorY)] = set(['W','S'])
            elif command in ('A','D'):
                #Make the first line a vertical one:
                canvas[(cursorX,cursorY)] = set(['A','D'])

        #Ypdate x and y
        if command == 'W' and cursorY > 0:
            canvas[(cursorX,cursorY)].add(command)
            cursorY = cursorY -1
        elif command == 'S' and cursorY < CANVAS_HEIGHT - 1:
            canvas[(cursorX,cursorY)].add(command)
            cursorY = cursorY +1
        elif command == 'A' and cursorX > 0:
            canvas[(cursorX,cursorY)].add(command)
            cursorX = cursorX -1
        elif command == 'D' and cursorX < CANVAS_WIDTH - 1:
            canvas[(cursorX, cursorY)].add(command)
            cursorX = cursorX +1
        else:
            #if the cursor doesn't mvoe because it would have moved off
            # the edge of the canvas, then don't change the set at
            #canvas[(cursorX, cursorY)]
            continue

        # If there's no set for (cursorX, cursorY), add and empty set:
        if (cursorX, cursorY) not in canvas:
            canvas[(cursorX,cursorY)] = set()

        #Add the direction string to this xy point's set:
        if command =='W':
            canvas[(cursorX, cursorY)].add('S')
        elif command =='S':
            canvas[(cursorX, cursorY)].add('W')
        elif command == 'A':
            canvas[(cursorX, cursorY)].add('D')
        elif command == 'D':
            canvas[(cursorX, cursorY)].add('A')
        
