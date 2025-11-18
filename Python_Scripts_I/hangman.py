import random, sys

#set up the constants:
# Try adding or chaning the string in HANGMAN_PICS to make a guillotine instan of a gallows:

HANGMAN_PICS = [r"""
    +==+
    |  |
       |
       |
       |
       |
   =====""",
   r"""
   +==+
    |  |
    0  |
       |
       |
       |
   =====""",
   r"""
   +==+
    |  |
    0  |
    |  |
       |
       |
   =====""",
   r"""
   +==+
    |  |
    0  |
   /|  |
       |
       |
   =====""",
   r"""
   +==+
    |  |
    0  |
   /|\ |
       |
       |
   =====""",
    r"""
   +==+
    |  |
    0  |
   /|\ |
   /   |
       |
   =====""",
    r"""
   +==+
    |  |
    0  |
   /|\ |
   / \ |
       |
   ====="""]

CATEGORY='Animals'
WORDS = 'AND BABBON BADGER BAT BEAR BEAVER CAMEL CAT CLAM COBRA COUGAR COYOTE CROW DEER DOG DONKEY DUCK EAGLE FERRET FOX FROG GOAT GOOSE HAWK LION LIZARD LLAMA MOLE MONKEY MOOSE MOUSE MULE NEWT OTTER WOL PANDA PARROT PINGEON PYTHON RABBIT RAM RAT RAVEN RHINO SALMON SEAL SHARK SHEEP SKUNK SLOTH SNKAE SPIDER STORK SWAN TIGER TOAD TROUT TURKEY TURTLE WEASE WHALE WOLD WOMBAT ZEBRA'.split()

def main():
    print('Hangman, by myself')
    missedLetters = [] #list of incorrect letter guesses.
    correctLetters = []
    secretWord = random.choice(WORDS)

    while True:
        drawHangman(missedLetters, correctLetters, secretWord)

        #Let the player enter their letter guess:
        guess = getPlayerGuess(missedLetters + correctLetters)

        if guess in secretWord:
            #Add the correct guess to correctLetters
            correctLetters.append(guess)

            #Check if the player has won:
            foundAllLetter = True #Start off assuming they've won.
            for secretWordLetter in secretWord:
                if secretWordLetter not in correctLetters:
                    foundAllLetter = False
                    break
            if foundAllLetter:
                print('Yes! The secret word is:', secretWord)
                print('You have won!')
                break
        else:
            #The player has guessed incorrectly:
            missedLetters.append(guess)

            #Check if plyaer has guessed too many tiems and lost.
            #"-1" is because we don't count the empty gallows in 
            #hangman.
            if len(missedLetters)== len(HANGMAN_PICS) -1:
                drawHangman(missedLetters, correctLetters, secretWord)
                print('You have run out of guesses!')
                print('The word was ""{}'.format(secretWord))
                break

def drawHangman(missedLetters, correctLetters, secretWord):
    print(HANGMAN_PICS[len(missedLetters)])
    print("The category is:", CATEGORY)
    print()

    #Show the incorrect guessed letters:
    print("Missed letters ", end="")
    for letter in missedLetters:
        print(letter, end=" ")
    if len(missedLetters)==0:
        print("No missed letters yet.")
    print()

    # Dsipaly the blanks for the secret word (one blank per letters):
    blanks = ['_'] * len(secretWord)

    #Replace blanks with correctly guessed letters:
    for i in range(len(secretWord)):
        if secretWord[i] in correctLetters:
            blanks[i] = secretWord[i]

    #Show the secret word with spaces in between eash letter:
    print(' '.join(blanks))


def getPlayerGuess(alreadyGuessed):
    """ Returns the letter the player entered. This function makes sure the player
    entered a single letter they haven't guessed bedore"""
    while True:
        print('Guess a letter.')
        guess= input('> ').upper()
        if len(guess) != 1:
            print('Please enter a single letter')
        elif guess in alreadyGuessed:
            print('ou have already guessed that letter. Choose again.')
        elif not guess.isalpha():
            print('Please enter a letter')
        else:
            return guess
        
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit() 