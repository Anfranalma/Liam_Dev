"""Rainbox, by myself"""
import time, sys

try: 
    import bext
except ImportError:
    print('This program requires the bext module, which you simply don''t have''')
    sys.exit()

print('Rainbow, by myself')
print('Ctrl+C to stop the program')
time.sleep(3)

indent = 0
indentIncreasing = True

try:
    while True:
        print(' ' * indent, end=' ')
        bext.fg('red')
        print('##', end=' ')
        bext.fg('green')
        print('##', end=' ')
        bext.fg('yellow')
        print('##', end=' ')
        bext.fg('blue')
        print('##', end=' ')
        bext.fg('magenta')
        print('##', end=' ')
        bext.fg('cyan')
        print('##', end=' ')
        bext.fg('purple')
        print('##')

        if indentIncreasing:
            #Increase the number of spaces:
            indent = indent + 1
            if indent == 60:
                #Change direction
                indentIncreasing = False
        else:
            #Decrease the number of spaces:
            indent = indent - 1
            if indent == 0:
                #Change direction
                indentIncreasing = True

        time.sleep(0.2)
except KeyboardInterrupt:
    sys.exit
