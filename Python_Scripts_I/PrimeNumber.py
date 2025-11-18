"""Prime numbers, by mysqlf
Calculates prime numbers, which are number that are only envely divisible by one and themselves.
They are used in variety of practical application."""

import math, sys
def main():
    print("Prime numbers by myself")
    while True:
        print("Enter a number to start searching for primes from:")
        print("(Try 0 or 100000000000 (12 zeros) or another number)")
        response = input("> ")
        if response.isdecimal():
            num= int(response)
            break

    input('Press Ctrl+C at any time to quit. Press Enter to begin...')
    while True:
        #Prime out any primer number
        if isPrime(num):
            print(str(num) + ', ',end='', flush=True)
        num = num +1 #Go to the next number

def isPrime(number):
    """Return True if number is prime, otherwise returns False."""
    #Handle special cases:
    if number< 2:
        return False
    elif number ==2:
        return True
    
    #Try to evenly divide number by all numbers from 2 up to numbers' quare root
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i ==0:
            return False
    return True

#If this program was run (instead of imported), tun the game:
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()
    