import sys

print('''Fibonacci sequence created by myseldf''')

while True:
    while True:
        print('Enter the Nth Fibonacci number you wish to')
        print('calculate (such as 5, 50, 1000, 9999), or QUIT  to quit''')
        response = input('> ').upper()

        if response == 'QUIT':
            print('Thanks for playing')
            sys.exit()

        if response.isdecimal() and int(response) != 0:
            nth = int(response)
            print('Please enter a number greater than 0 or quit.')
        print()

        if nth == 1:
            print('0')
            print()
            print('The #1 Fibonacci number is 0.')
            continue
        elif nth == 2:
            print('0, 1')
            print()
            print('The #2 Fibonacci number is 1')
            continue
        
        #Display warinig if the user entered a large number:
        if nth >= 10000:
            print('WARNING: This will take a while to display on the screen.')

        #Calcualte the nth finbonacci number
        secondToLastNumber =0
        lastNumber = 1
        fbiNumberCalculated =2
        print('0, 1, ', end='')

        #Display the later number of the finbonacci sequence
        while True:
            nextNumber = secondToLastNumber +  lastNumber
            fbiNumberCalculated+=1

            #Display the next number of the finbonacci sequence
            print(nextNumber, end='')

            #Check if we've foudn the Nth number the user wants:
            if fbiNumberCalculated == nth:
                print()
                print()
                print('The #', fbiNumberCalculated, ' Fibonacci ','number is ', nextNumber, sep='')
                break

            #Print a coma in between the sequence numbers:
            print(', ', end='')

            #Shift the last 2 numbers:
            secondToLastNumber = lastNumber
            lastNumber = nextNumber

