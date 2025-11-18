print('Multiplication table created by myself')

print('  |   0   1   2   3   4   5   6   7   8   9   10    11   12    13    14    15    16    17    18    19    20')
print('--+--------------------------------------------------------------------------------------------------------')
#Dipaly each row of products:
for number1 in range(0,21):
    #Print the vertical numbers labels:
    print(str(number1).rjust(2), end=' ')

    #Print a separating bar:
    print('|', end='')
    for number2 in range(0,21):
        #print the product followed by a space:
        print(str(number1 * number2).rjust(4), end=' ')

    print()