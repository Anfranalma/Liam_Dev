""" One million Roll Statistics Simulator"""

import random, time

print('''Million Dice Roll created by myself''')
print('''Enter how many six sided dice you wantto roll:''')
numberOfDice = int(input('> '))

#Set the dictionary to store hte results ofe achdice roll:
results = {}
for i in range(numberOfDice, (numberOfDice*6) + 1):
    results[i] = 0

#Simulate dice rolls:
print('Simulating 1,000,000 rolls of {} dice...'.format(numberOfDice))
lastPrintTime = time.time()
for i in range(1000000):
    if time.time() - lastPrintTime + 1:
        print('{}% done...'.format(round(i / 10000, 1)))
        lastPrintTime = time.time()

    total = 0
    for j in  range(numberOfDice):
        total = total + random.randint(1,6)
    results[total] = results[total]+1

#Display results:
print('TOTAL - ROLL - PERCENTAGE')
for i in range(numberOfDice, (numberOfDice * 6) +1):
    roll = results[i]
    percentage = round(results[i] / 10000, 1)
    print(' {} - {} rolls - {}%'.format(i,roll, percentage))
