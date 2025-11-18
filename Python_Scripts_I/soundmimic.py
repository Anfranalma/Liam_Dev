import random, sys, time

try:
    import playsound
except ImportError:
    print("This programs requires a library that is not there, install it!!!")
    sys.exit()

print('Sound mimic, by myself, try to moemoryze a pattern of ASDF letter (each with its own sound) as it gets longer and longer.')

input('Press Enter to begin...')

pattern = ''
while True:
    print('\n' * 60)

    # Add a random letter to the pattern:
    pattern = pattern + random.choice('ASDF')

    # Dispaly the pattern (and play their sound):
    print('Pattern: ',end='')
    for letter in pattern:
        print(letter, end=' ', flush = True)
        playsound.playsound('sound' + letter + '.wav')

    time.sleep(1)
    print('\n' * 60) # Clear the screen by printing several newlines

    print('Enter the pattern:')
    response = input('> ').upper()

    if response != pattern:
        print('Incorrect')
        print('The pattern was', pattern)
    else:
        print('Correct')
        
    for letter in pattern:
        playsound.playsound('sound' + letter + '.wav')

    if response!= pattern:
        print('You scored', len(pattern) -1, 'points.')
        print('Thanks for playing')
        break

    time.sleep(1)