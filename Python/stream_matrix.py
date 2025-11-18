"""Digital Stream, by Angel Albanez"""

import random, shutil, sys, time

# Set up constants
MIN_STREAM_LENGTH = 10 #from 1 to 50
MAX_STREAM_LENGTH = 20 # from to 100
PAUSE = 0.1 # from 0.0 to 2.0
STREAM_CHARS = ['0', '1','2','3','4','5','6','7','8','9',':', '・', '.', '"', '=', '*', '+', '-', '<', '>','\uff66', '\uff72', '\uff78', '\uff7a', '\uff7f', '\uff81', '\uff83', '\uff84', '\uff85', '\uff8b', '\uff8e', '\uff8f', '\uff9d','日','\u30ca', '\u30fc', '\u30a2', '\u30ca', '\u30fc', '\u30c3', '\u30b7', '\u30e5', '\u30cc', '\u30e1', '\u30c3', '\u30cb', '\u30b5', '\u30b3', '\u30e3', '\u30e1', '\u30ee', '\u30ca', '\u30e1', '\u30b1', '\u30a3', '\u30ca', '\u30e9', '\u30bb', '\u30cd', '\u30b9', '\u30bf', '\u30cc', '\u30f3', '\u30d7', '\u30cd', '\u30e9', '\u30e1', '\u30b8']

# Density can range from 0.0 to 1.0
DENSITY = 0.04

# Get the size of the terminal window:
WIDTH = shutil.get_terminal_size()[0]

# We can't print to the last column on Windows without it adding a
# new line automatically, so reduce the width by one:
WIDTH -= 1

print('Digital Stream, By Angel Albanez')
print('Press Ctrl + C to quit')
time.sleep(2)

try:
    # For each column, when the counter is 0, no stream is shown;
    # otherwise, it acts as a counter for how many times a '1' or '0'
    # should be displayed in that column
    columns = [0] * WIDTH
    while True:
        # Set up the counter for each column:
        for i in range(WIDTH):
            if columns[i] == 0:
                if random.random() <= DENSITY:
                    # Start a stream on this column
                    columns[i] = random.randint(MIN_STREAM_LENGTH, MAX_STREAM_LENGTH)

            # Display an empty space or a '1'/'0' character
            if columns[i] > 0:
                print(random.choice(STREAM_CHARS), end='')
                columns[i] -= 1
            else:
                print(' ', end='')

        print()  # print a newline at the end of the row of columns
        sys.stdout.flush()  # Make sure the text appears on the screen
        time.sleep(PAUSE)

except KeyboardInterrupt:
    sys.exit()
