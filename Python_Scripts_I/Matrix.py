import random,shutil, sys, time

#Set the constants:
MIN_STREAM_LENGTH = 6
MAX_STREAM_LENGTH = 14
PAUSE = 0.1

symbols = "ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍｦｲｸｺｿﾁﾄﾉﾌﾔﾖﾙﾚﾛﾝ\":・.\"=*+-<>0123456789Z"
ascii_values = [ord(char) for char in symbols]
STREAM_CHARS = symbols 
                
DENSITY = 0.015 

#GET THE SIZE OF THE TERMINAL WINDOWS
WIDTH = shutil.get_terminal_size().columns
WIDTH -=1

print('Print digital stream, by myself')
time.sleep(2)

try:
    '''For each dolumn, when the counter is 0, no stream is shown.
    Otherwise, it acts as a counter for how many times a 1 or 0
    should be displayed in that column'''
    columns = [0]*WIDTH
    while True:
        #set the counter for each column:
        for i in range(WIDTH):
            if columns[i] == 0:
                if random.random() < DENSITY:
                    #Start a stream on that column:
                    columns[i] = random.randint(MIN_STREAM_LENGTH,MAX_STREAM_LENGTH)

            #Diplay an empty space or a 1/0 character
            if columns[i] > 0:
                print(random.choice(STREAM_CHARS),end='')
                columns[i] -= 1
            else:
                print(' ',end='')
        print()
        sys.stdout.flush() #make sure that text appears on the screen
        time.sleep(PAUSE)
except KeyboardInterrupt:
    sys.exit()

