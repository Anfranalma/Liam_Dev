import random, sys, time

print('Fast draw by myself ')
print()
print('Time to test your relfexes and see if you are the fastest')
print('draw in the west!')
print('Ehen you see "Draw", you have 0.3 secons to press Enter.')
print('But you lose if you pres enter before "DRAW" appears')
print()
input('Press Enter to begin...')

while True:
    print()
    print('It is high moon...')
    time.sleep(random.randint(20,50) / 10.0)
    print('DRAW!')
    drawTime = time.time()
    input() #This funciton cal ldoesn't return until Enter is presssed.
    timeElapsed = time.time() - drawTime

    if timeElapsed < 0.01:
        #If the player pressed enter before DRAW! appeared! the input()
        # call returns almost instantly
        print('You drew before "DRAW!" appeard, you loose')
    elif timeElapsed > 0.03:
        timeElapsed = round(timeElapsed,4)
        print('You took', timeElapsed, 'seconds to draw. Too slow')
        print('You are the fastest draw in the west! You win!')
    else:
        timeElapsed = round(timeElapsed, 4)
        print('You took', timeElapsed, 'seconds to draw. Good job')
        print('You are the fastest draw in the west! You win!')

    print('Enter QUIT to stop, or press Enter to play again.')
    response = input('> ').upper()
    if response == 'QUIT':
        print('Thanks for playing!')
        sys.exit() #quit the program.