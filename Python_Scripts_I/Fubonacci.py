import sys 

print('Fubonacci sequences created by myself')

while True: #Main program loop
    while True: #Keep asking until the user enters a valid input
        print('Eter the Nth fibonacci number you wish to')
        print('calculate (such as 5, 50, 1000, 9999), or QUIT to quit:')
        response = input('> ').upper()

        if response == 'QUIT':
            print('Thanks for playing!')
            sys.exit()

        if response.isdecimal() and int(response) != 0 :
            nth = int(response)
            break

        
