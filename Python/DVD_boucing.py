"""Boucing DVD Logo. A bouding DV logo animation. 

Note: Don't recize the termina lwindows while this program is running. """

import sys, random, time

try:
    import bext
except ImportError:
    print("This programs requiress the bext module, which you")
    print("can install by following the instructions at")
    print('https://pypi.org/project/Bext')
    sys.exit()

#Set up the constants
WIDTH, HEIGHT = bext.size()

#We cannot print to the last column on windows withouth it adding a new line automatically, so recude the width by one
WIDTH -=1

NUMBER_OF_LOGO=5
PAUSE_AMOUNT = 0.2
COLORS = ['red','green','yellow','magenta','cyan','blue']

UP_RIGHT = 'ur'
UP_LEFT = 'ul'
DOWN_RIGHT='dr'
DOWN_LEFT = 'dl'
DIRECTIONS = (UP_RIGHT,UP_LEFT,DOWN_RIGHT,DOWN_LEFT)


#key names for logo dictionaries:
COLOR = 'color'
X= 'x'
Y='y'
DIR ='direction'

def main():
    bext.clear()

    #Generate some logos
    logos = []
    for i in range(NUMBER_OF_LOGO):
        logos.append({COLOR: random.choice(COLORS), X:random.randint(1, WIDTH -4),
                      Y: random.randint(1, HEIGHT - 4),
                      DIR: random.choice(DIRECTIONS)})
        
        if logos[-1][X] % 2 ==1:
            #Make sure X is even so it can hit the corner.
            logos[-1][X] -= 1

    cornerbounces = 0 # count how many times a logo his a corner
    while True:
        for logo in logos: #hangles each logo in the logos list
            #Erase the logo's current location:
            bext.goto(logo[X], logo[Y])
            print(' ', end='') #Try commenting this line out

            oringalDirection = logo[DIR]

            #sEE IF THE LOGO BOUNCES OFF THE CORNERS:
            if logo[X]==0 and logo[Y] ==0:
                logo[DIR] = DOWN_RIGHT
                cornerbounces += 1
            elif logo[X] == 0 and logo[Y] == HEIGHT -1:
                logo[DIR] = UP_RIGHT
                cornerbounces += 1
            elif logo[X] == WIDTH -3 and logo[Y] ==HEIGHT -1:
                logo[DIR] = UP_LEFT
                cornerbounces += 1

            #See if the logo counes off the left edge:
            elif logo[X] ==0 and logo[DIR] == UP_LEFT:
                logo[DIR] = UP_RIGHT
            elif logo[DIR] == 0 and logo[DIR] == DOWN_LEFT:
                logo[DIR] == DOWN_RIGHT

            #See if the logo bounces off the right edge:
            #(WIDTH -3 because 'DVD' has 3 letters.)
            elif logo[X] == WIDTH -3 and logo[DIR] == UP_RIGHT:
                logo[DIR] = UP_LEFT
            elif logo[X] == WIDTH - 3 and logo[DIR] ==DOWN_RIGHT:
                logo[DIR] == DOWN_LEFT

            #See if the logo bounces off the top edge:
            elif logo[Y] == 0 and logo[DIR] == UP_LEFT:
                logo[DIR] == DOWN_LEFT

            #See if the logo bounces off the top edge:
            elif logo[Y] ==0 and logo[DIR] == UP_LEFT:
                logo[DIR] = DOWN_LEFT
            elif logo[Y] == 0 and logo[DIR] == UP_RIGHT:
                logo[DIR] = DOWN_RIGHT

            #See if the logo bounces off the bottom edge:
            elif logo[Y] == HEIGHT -1 and logo[DIR] == DOWN_RIGHT:
                logo[DIR] = UP_LEFT
            elif logo[Y] ==HEIGHT -1 and logo[DIR] == DOWN_RIGHT:
                logo[DIR] = UP_RIGHT

            if logo[DIR] != oringalDirection:
                #Change color when the logo bounces:
                logo[COLOR] = random.choice(COLORS)

            #Move the logo, (X moves by 2 because th terminal
            # characters are twice as tall as they are wide.)
            if logo[DIR] ==UP_RIGHT:
                logo[X] += 2
                logo[Y] -= 1
            elif logo[DIR] ==UP_LEFT:
                logo[X] -=2
                logo[Y] -=1
            elif logo[DIR] == DOWN_RIGHT:
                logo[X] += 2
                logo[Y] += 1
            elif logo[DIR] == DOWN_LEFT:
                logo[X] -= 2
                logo [Y] += 1

            #Display number of corner bounce:
            bext.goto(5, 0)
            bext.fg('white')
            print('Corner bounces: ', cornerbounces, end='')

            for logo in logos:
                #Draw the logos at their new location:
                bext.goto(logo[X], logo[Y])
                bext.fg(logo[COLOR])
                print('DVD', end='')

            bext.goto(0, 0)
            sys.stdout.flush() #
            time.sleep(PAUSE_AMOUNT)

#if this program was run(instead of imported), run the game:
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print()
        print('Boucing DV logo, by fulano')
        sys.exit() #When Ctrl + C is pressed end the program.
