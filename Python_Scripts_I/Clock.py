import sys, time 
import sevseg

try:
    while True:
        #Cler this screen by printing several newlines
        print('\n'*50)

        #Get the current time from computer's clock:
        currentTime = time.localtime()

        #%12 so we use 12-hours clock, not 24-hours clock
        hours = str(currentTime.tm_hour%12)
        if hours == '0':
            hours = '12' #12-hours clock show 12:00 not 00:00
        
        minutes = str(currentTime.tm_min)
        seconds = str(currentTime.tm_sec)

        #Get the digit string from the sevseg module:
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
        print()
        print('Press Ctrl-C to quit.')

        #keep looping untils the seconds changes:
        while True:
            time.sleep(0.01)
            if time.localtime().tm_sec!= currentTime.tm_sec:
                break
except KeyboardInterrupt:
    print('Digital clock, by myself')
    sys.exit()