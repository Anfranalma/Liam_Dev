"""Countdown
Show a countdown timer animariotn using a seven-segment display
Press Ctrl-C to stop
"""
import sys, time
import sevseg
import os

#(!) Change this to any number of seconds:
secondsLeft = 30 #We have to ensure this value is int and not a decimal value

try:
    while True:
        #Clear the screen by printing several newlines:
        #print('\n' * 60)
        os.system('clear')

        #Get the hours, minutes, seconds from secondsLeft
        # Fro example: 7265 is 2 hours, 1 minute, 5 seconds
        # So 7265 // 3600 is 2 hours:
        hours = str(secondsLeft // 3600)
        # and 7265 % 3600 is 65 and 65 // 60 is 1 minute
        minutes = str((secondsLeft % 3600)//60)
        # And 7265 % 60 is 5 seconds:
        seconds = str(secondsLeft % 60)

        #Get the digit strings from the sevseg module:
        hDigits = sevseg.getSevSegStr(hours, 2)
        hTopRow, hMiddleRow, hBottomRow = hDigits.splitlines()

        mDigits = sevseg.getSevSegStr(minutes, 2)
        mTopRow, mMiddleRow,mBottomRow = mDigits.splitlines()

        sDigits = sevseg.getSevSegStr(seconds,2)
        sTopRow, sMiddleRow, sBottomRow = sDigits.splitlines()

        #Display the digits
        print(hTopRow       +'      '+ mTopRow      + '     ' + sTopRow)
        print(hMiddleRow    +'  *   '+ mMiddleRow   + '  *  ' + sMiddleRow)
        print(hBottomRow    +'  *   '+ mBottomRow   + '  *  ' + sBottomRow)

        if secondsLeft == 0:
            print()
            print('     * * * *  BOOM  * * * *')
            break

        print()
        print('Press Ctrl + C to quit.')

        time.sleep(1) #Insert a one second pause, a franctioin will make it go faster
        secondsLeft -=1
except KeyboardInterrupt:
    print('Countdown, by Angel Albanez')
    sys.exit() #When Ctrl + C is pressed, end the program

