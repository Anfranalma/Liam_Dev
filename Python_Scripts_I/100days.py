'''Day 95 '''
# msg = 'absentimindedness'
# s = list(msg[:4])[::-1]
# print(s)

'''Day 94''' 
# for i in range(4):
#     print(0.1 + i * 0.25)

'''Day 91'''
# clcoding = 'absentimindedness'
# print(list(clcoding))

''' Day 90'''
# num = [10,20,30,40,50]
# num[1:4] = [15,25,35]
# print(num)

'''Day 89'''
# print(1+True+True+True+True+True+True+True+True+True+False+False+False+False+False+False+False+False)

'''Day 89'''
# num = (10,20,30,40,50)
# num[1:4] = (15,25,35)
# print(num)


'''Day 87'''
# a = "Hello"
# b = "Hello"
# print(f"a is b: {a is b}")
# print(f"a == b: {a == b}")

'''Day 86'''
# s = set([1, 0, 2, 0, 3])
# s.remove(0)
# print(s)

'''Day 85'''
# my_list = [60, 70, 80, 90, 100]
# result = my_list[::-1]
# print(result)
def find_sumup(cadena):
    valores = {
    "a" : 1,
    "b" : 2,
    "c" : 3,
    "d" : 4,
    "e" : 5,
    "f" : 6,
    "g" : 7,
    "h" : 8,
    "i" : 9,
    "j" : 10,
    "k" : 11,
    "l" : 12,
    "m" : 13,
    "n" : 14,
    "o" : 15,
    "p" : 16,
    "q" : 17,
    "r" : 18,
    "s" : 19,
    "t" : 20,
    "u" : 21,
    "v" : 22,
    "w" : 23,
    "x" : 24,
    "y" : 25,
    "z" : 26}

    cdn = list(cadena);
    # for item, value in valores.items():
    #     print(item + " : " + str(value))
    sumup = 0
    for item in cdn:
        for x in valores:
            if item == '':
                continue
            if item == x:
                sumup += valores[x]

    print(sumup)

find_sumup("angel albanez")