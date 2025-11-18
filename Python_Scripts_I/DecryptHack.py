print("The Ceaser cypher decrypter")
print()
print("enter the encrypter Caesar cypher message to hack.")
message = input("> ")

#every possible symbol that can be encrypter/decrypter
SYMBOLS  = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for key in range(0, len(SYMBOLS)):
    translated = ''

    #Decryp the symbol in the message
    for symbol in message:
        if symbol in SYMBOLS:
            #get the encrypted (or decrypted) number for this symbol
            num=SYMBOLS.find(symbol) #get the number of the symbol
            num = num - key
            #handle the wrap-around if the num is larger tahn the lenght of 
            if num < 0:
                num = num + len(SYMBOLS)

            translated+=SYMBOLS[num]
        else:
            #just add the sybol without encryting/decrypting
            translated += symbol

    print('key #{}: {}'.format(key, translated))