import pprint

bands = ['Guns N'' Rpses','Nirvana','Megadeth','Iron Maiden','Metallica','Poisin','The Misfits','Pearl Jam','Alice in Chains','Garbage','Oasis','Apoclaliptica','Soundgarden']

foundation =[1987, 1989, 1986, 1979, 1982,1984,1980,1989,1989,1991,1991,1995,1988]

listOfBands = list(zip(bands,foundation))

pprint.pp(listOfBands)

listOfBands.append(('Bon Jovi',1984))
listOfBands.append(('Judas Priest',1978))
listOfBands.append(('Type Of Negative',1989))
quantityOfBands = len(listOfBands)

listOfNumber = list(range(1,quantityOfBands))

listedBands = list(zip(listOfNumber,listOfBands))

pprint.pp(listedBands)