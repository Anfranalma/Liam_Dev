"""
Finds all the factor of a number
"""

import math, sys
print('''Factor Finder
      A number's factors are 2 numbers that, when multiplied with each other
      produce the number. For example 2 x 13 = 26, so 2 and 13 are factor of 26. 1 x 26 = 26
      are also factor of 26. We say that 26 has four factors: 1, 2, 13, 26.
      
      If a number only has 2 factor (1 and itself) we call that a prime
      number, Otherwise we call it a composite number.''')

while True: #Main program loop
    print('enter a positive whole number t ofactor (or QUIT):')
    response = input('> ')
    if response.upper() == 'QUIT':
        sys.exit()

    if not (response.isdecimal() and int(response)>0):
        continue
    number = int(response)

    factors = []

    #Find the factors of number:
    for i in range(1, int(math.sqrt(number)) +1):
        if number % i ==0:
            factors.append(i)
            factors.append(number//i)

    #Convert to a set to get rid of duplicate factorS:
    factors = list(set(factors))
    factors.sort()

    #Display the results:
    for i, factor in enumerate(factors):
        factors[i] = str(factor)
    print(', '.join(factors))