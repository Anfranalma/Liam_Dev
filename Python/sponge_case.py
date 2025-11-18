"""spngcase by myself"""

import random
try:
    import pyperclip # pyperclip copies text to the clipboard.
except ImportError:
    pass

def main():
    print('''spongcase by myself, enter your message:''')
    spongetext = englishToSongecase(input('>'))
    print()
    print(spongetext)
    
    try:
        pyperclip.copy(spongetext)
        print('copied spongetext to clipboard.')
    except:
        pass
    
def englishToSongecase(message):
    '''Return the spongtext from the given English text.'''
    spongetext = ''
    useUpper = False
    
    for character in message:
        if not character.isalpha():
            spongetext += character
            continue
        
        if useUpper:
            spongetext += character.upper()
        else:
            spongetext += character.lower()
            
        #Flig the case, 90% of the time
        if random.randint(1,100)<=90:
            useUpper = not useUpper # flip the case
    return spongetext

if __name__ == '__main__':
    main()