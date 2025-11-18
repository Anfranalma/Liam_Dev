import math, sys

print('''Factor finder by myself
      
      A number's factor are 2 numbers that, when multiplied with each
      other, produce the number. Fro example, 2 x 13 = 26, so 2 and 13 are
      factor of 26. 1 x 26 = 26, so 1 and 26 are also factor of 26. We 
      say that 26 has four factor: 1,2,13,26.end=
      If a number only has 2 factors (1 and itself), we call that a prime
      number. Otherwise, we call it a composite number.end=
      Can you discover some prime numbers?
      ''')

while True:
    print('Enter a positive whole number to factor (or Quit):')
    response = input('> ')
    if response.upper() == 'QUIT':
        sys.exit()

    if not (response.isdecimal() and int(response) > 0 ):
        continue
    number = int(response)

    factors = []
    for i in range(1, int(math.sqrt(number))+1):
        if number % i == 0:
            factors.append(i)
            factors.append(number//i)

    #convert to a set to get rif of duplicate factors:
    factors = list(set(factors))
    factors.sort()

    #diplay the result:
    for i, factor in enumerate(factors):
        factors[i] = str(factor)
    print(','.join(factors))