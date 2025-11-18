import random, sys, time

PAUSE = 0.15

ROWS = [
    #123456789 <- use to measure the number of spaces:
    '       ##',
    '      #{}-{}#',
    '     #{}---{}#',
    '    #{}-----{}#',
    '   #{}------{}#',
    '  #{}------{}#',
    '  #{}-----{}#',
    '   #{}---{}#',
    '   #{}-{}#',
    '    ##',
    '   #{}-{}#',
    '   #{}---{}#',
    '  #{}-----{}#',
    '  #{}------{}#',
    '   #{}------{}#',
    '    #{}-----{}#',
    '     #{}---{}#',
    '      #{}-{}#'
]

try:
    print('DNA Aimation, by myself')
    print('Press Ctrl-C to quit.')
    time.sleep(2)
    rowIndex =0

    while True:
        #increment rowIndez to draw next row:
        rowIndex += 1
        if rowIndex == len(ROWS):
            rowIndex = 0

        #Row indexes 0 and 9 don't have nucleotides:
        if rowIndex == 0 or rowIndex == 9:
            print(ROWS[rowIndex])
            continue

        #select randowm nucleotide paris, guanine-cytosine and adenine-thyamine:
        randomSelection = random.randint(1,4)
        if randomSelection == 1:
            leftNucleotide, rightNucleotide = 'A', 'T'
        elif randomSelection == 2:
            leftNucleotide, rightNucleotide = 'T', 'A'
        elif randomSelection == 3:
            leftNucleotide, rightNucleotide = 'C', 'G'
        elif randomSelection == 4:
            leftNucleotide, rightNucleotide = 'G', 'C'

        #print the row
            print(ROWS[rowIndex].format(leftNucleotide,rightNucleotide))
            time.sleep(PAUSE) #Add a slight pause
except KeyboardInterrupt:
    sys.exit() #When Ctrl-C is pressed, exit the program.
