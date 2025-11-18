#import libraries
import numpy as np
import torch

#create the vector
nv= np.array([[1,2,3,4]])
print(nv), print(' ')

#trnaspose vector
nvT = nv.T
print(nvT)
print()

#transpose of the transpose vector
nvTT = nvT.T
print(nvTT)