try:
    import pyperclip
except ImportError:
    pass #if pyperclip is not installed, do nothing.

SYMBOLS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

print("Ceasar cyphere")
print("the Ceasar cypher ecrybps letters by shifting them over by a")
print("key number. For example, a key of 2 means the letter A is")
print("encrypter into C, the letter B encrypted into D, and so on.")
print()


while True: #keep asking until the user enters 'e' or 'd'
    print("Do you want to (e)ncrypt, (d)ecrypt?")
    response = input("> ").lower()
    if response.startswith("e"):
        mode="encrypt"
        break
    elif response.startswith("d"):
        mode="decrypt"
        break
    print("Please enter either 'e' or 'd'.")

while True: #keep asking until the user enters a valid response
    maxKey = len(SYMBOLS)-1
    print("Please enter the key (o to {})".format(maxKey))
    response = input("> ").upper()
    if not response.isdecimal():
        continue

    if 0 <= int(response) <= len(SYMBOLS):
        key = int(response)
        break

#let the user enter the message to be encrypted or decrypted
print('Enter the message to be {} encrypted or decrypted:'.format(mode))
message = input("> ")

#Ceasar cypher only works with uppercase letters
message = message.upper()

#store the encrypted/decrypted form of the message
translated = ''

for symbol in message:
    if symbol in SYMBOLS:
        #get the encrypted (or decrypted) number for this symbol
        num=SYMBOLS.find(symbol) #get the number of the symbol
        if mode=="encrypt":
            num = num + key
        elif mode=="decrypt":
            num = num - key
            #handle the wrap-around if the num is larger tahn the lenght of 
            #SYMBOLS or less thant 0
        if num >= len(SYMBOLS):
            num = num -len(SYMBOLS)
        elif num < 0:
            num = num + len(SYMBOLS)

        #add encrypted number to translated string
        translated += SYMBOLS[num]
    else:
        #just add the sybol without encryting/decrypting
        translated += symbol

print(translated)
try:
    pyperclip.copy(translated)
    print('Full {}ed text copied to clipboard.'.format(mode))
except:
    pass #do nothing if pyperclip is not installed.