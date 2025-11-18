import sys, time 
import sevseg
import math

#secondsLeft = math.floor(10.5)
print(51//2)
secondsLeft = int(input('How many seconds would you like to live? '))

print(type(secondsLeft))



try:
    while True:
        #Cler this screen by printing several newlines
        print('\n'*50)


        #Get the hours/minutes/seconds from secondsLeft
        #For example: 7265 is 2 hours, 1 minute, and 5 seconds
        #so 7265 // 3600 is 2 hours:

        hours = str(secondsLeft // 3600)

        #and 7265 % 3600 is 65 and 65 // 60 is 1 minute:
        minutes = str((secondsLeft % 3600) // 60)

        #and 7562 % 60 is 5 seconds:
        seconds = str(secondsLeft % 60)

        #Get ehe digit string from the sevseg module:
        hDigits = sevseg.getSevSegStr(hours,2)
        hTopRow,hMiddleRow,hBottomRow = hDigits.splitlines()

        mDigits = sevseg.getSevSegStr(minutes,2)
        mTopRow,mMiddleRow,mBottomRow = mDigits.splitlines()

        sDigits = sevseg.getSevSegStr(seconds,2)
        sTopRow,sMiddleRow,sBottomRow = sDigits.splitlines()

        #Display the digits:
        print(hTopRow   +'     '+mTopRow   +'     '+sTopRow)
        print(hMiddleRow+'  *  '+mMiddleRow+'  *  '+sMiddleRow)
        print(hBottomRow+'  *  '+mBottomRow+'  *  '+sBottomRow)

        if secondsLeft == 0:
            print()
            print('   ****BOOM****')
            break
    
        print()
        print('Press Ctrl-C to quit.')

        time.sleep(1)
        secondsLeft -= 1
except KeyboardInterrupt:
    print('Contdown, by myself')
    sys.exit()