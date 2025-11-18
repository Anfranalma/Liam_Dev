friends = {
    'sam': '99912222',
    'tom': '11122222',
    'harry': '12299933'
}

def look_for(name, dic=friends):
    for nam, phone in dic.items():
        if name == nam:
            print(name + ' ' + phone)
            return
    # Only print 'Not found' if no match is found after the loop ends
    print('Not found')
    

# Call the function
if __name__ == '__main__':
    valu = str(input('> '))
    look_for(valu)