print('Periodic table of elements, created by myself')

import csv, sys, re
#Read in all the data from peiordictable.csv
elementsFile = open('periodictable.csv', encoding='utf-8')
elementsCsvReader = csv.reader(elementsFile)
elements  = list(elementsCsvReader)
elementsFile.close()

ALL_COLUMNS = ['Atomic Number','Simbol','Element','Origin of name','Group','Period','Atomic weight','Density','Melint point','Boiling point','Specific heat capacity','electronegativity','Abundance in earth\'s crust']

#To justify the text, we need to find the longest string in ALL_COLLUMNS
LONGEST_COLUMN = 0
for key in ALL_COLUMNS:
    if len(key) > LONGEST_COLUMN:
        LONGEST_COLUMN = len(key)

#Put all the elements data into a data structure:
ELEMENTS ={} #The data structure that stores all the elements data
for line in elements:
    element = {'Atomic Number': line[0],
             'Symbol':        line[1],
             'Element':       line[2],
             'Origin of name':line[3],
             'Group':         line[4],
             'Period':        line[5],
             'Atomic weight':line[6] + ' u', #atomic mass unit
             'Density':       line[7] + ' g/cm^3', #grams / cubic cm 
             'Melint point':  line[8] + ' K', #kelvin
             'Boiling point': line[9] + ' K', #kelvin
             'Specific heat capacity':      line[10] + ' J(g*K)',
             'electronegativity':           line[11],
             'Abundance in earth\'s crust': line[12] + ' mg/kg'}
    
    for key, value in element.item():
        #remove the roman numerals
        element[key] = re.sub('r\[(I|V|X)+\]','',value)

    ELEMENTS[line[0]] = element
    ELEMENTS[line[1]] = element

print('Periodic Table of Elements')
print('By myself')
print()

while True:
    #Show the table and let the user select an element
    print('''               Periodic table of Elements
        1   2   3   4   5   6   7   8   9   10  11  12  13  14  15  16  17  18
    1   H                                                                   He
    2   Li  Be                                          B   C   N   O   F   Ne
    3   Na  Mg                                      A   l   Si  P   S   Cl  Ar
    4   K   Ca  Sc  Ti  V   Cr  Mn  Fe  Co  Ni  Cu  Zn  Ga  Ge  As  Se  Br  Kr
    5   Rb  Sr  Y   NZ  Nb  Mo  Tc Ru  Rh   Pd  Ag  Cd  In  Sn  Sb  Te  I   Xe
    6   Cs  Ba  La  Hf  Ta  W   Re  Os  Ir  Pt  Au  Hg  FT  Pb FBi  Po  At  Rn
    7   Fr  Ra  Ac  Rf  Db  Sg  Bh  Hs  Mt  Ds  Rg  Cn  Nh  Fl  Mc  Lv  Ts  Og
          
            Ce  Pr  Nd  Pm  Sm  Eu  Gd  Tb  Dy  Ho  Er  Tm  Yb  Lu
            Th  Pa  U   Np  Pu  Am  Cm  Bk  Cf  Es  Fm  Md  No  Lr''')
    
    print('Enter a symbol or amtomic number to examine, or QUIT to quit.')
    response = input('> ')

    if response == 'QUIT':
        sys.exit()

    #Display the selected element
    if response in ELEMENTS:
        for key in ALL_COLUMNS:
            keyJustified = key.rjust(LONGEST_COLUMN)
            print(keyJustified + ':'+ ELEMENTS[response][key])
        input('Press Enter to continue...')

