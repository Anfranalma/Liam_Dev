'''collatz simple impossible probleme'''

import sys, time

print('''Collatz sequence, or the 3n+1 problem
      by myself''')

print(''' The collatz sequence is a sequence of number produced from a starting
      number n, following three rules:
      
      1) if n is even, the next numbre n is n/2
      2) if n is odd, the next number n is n *3 +1
      3) if n is 1, stop. Otherwise repeat.''')

print('Enter a starting number (greater than 0) or quit:')
response = input('> ')

if not response.isdecimal() or response == '0':
    print('you must enter an integer greater than 0.')
    sys.exit()

n = int(response)
print(n, end='',flush=True)
while n != 1:
    if n %2 == 0:
        n = n //2
    else: 
        n = n *3 +1

    print(', '+str(n), end='',flush=True)
    time.sleep(0.1)
print()