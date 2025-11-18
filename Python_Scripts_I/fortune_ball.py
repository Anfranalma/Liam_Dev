import random, time

def slowSpacePrint(text,interval=0.1):
    """Slowly disply a text with spaces in between each letter
    and lowercase letter i's"""
    for character in text:
        if character == 'I':
            # I's are displayed in lowercase for style:
            print('i ', end='', flush=True)
        else:
            # all other characters are displayed normally
            print(character + ' ',end='',flush=True)
            time.sleep(interval)
    print()
    print()
    
    #Prompt for a question
slowSpacePrint('MAGIN FORTUNE BALL, BY MYSELF')
time.sleep(0.5)
slowSpacePrint('Ask me your yes/no question.')
input('> ')

#Display a brief reply:
replies = [
    'LET ME THINK ON THIS...',
    'AN INTERESTING QUESTION...',
    'HMMM... ARE YOU SURE YOU WANT TO KNOW..?',
    'DO YOU THINK WOME THINGS ARE BEST LEFT UNKOWN...?',
    'I MIGHT TELL YOU, BUT YOU MIGHT NOT LIKE THE ANSWER...',
    'YES... NO... MAYBE... i WILL THINK ON IT...',
    'AND WHAT WILL YOU DO YOU WHEN YOU KNOW THE ANSWER?, WE SHALL SEE...',
    'i SHALL CONSULT MY VISIONS',
    'YOU MAY WNAT TO SIT DOWN FOR THIS...'
]
slowSpacePrint(random.choice(replies))

slowSpacePrint('.' * random.randint(4,12),0.7)

#Dramatic pause:
slowSpacePrint('I HAVE AN ANSWER..', 0.2)
time.sleep(1)
answer = [
    'YES, FOR SURE',
    'MY ANSWER IS NO',
    'ASK ME LATER',
    'I AM PROGRAMMED TO SAY YES',
    'THE STARTS SAYS YES, BUT I SAY NO',
    'I DUNNO MAYBE',
    'FOCUS AND ASK ONEC MORE',
    'DOUBFUL, VERY DOUBTFUL',
    'AFFIRMATIVE',
    'YES, THOUGH YOU MAY NOT LIKE IT',
    'NO, BT YOU MAY WISH IT WAS SO'
]
slowSpacePrint(random.choice(answer), 0.05)