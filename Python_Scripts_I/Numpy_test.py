import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr)
print(type(arr))
print(np.__version__)

print('\n\n\n')
print("================DIFFERENT TYPES OF ARRAYS================")
a = np.array(42)
b = np.array([1, 2, 3, 4, 5, 6, 7])
c = np.array([[1,2,3],[4,5,6]])
d = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

#create an array automatically wih 5 dimensions

e = np.array([1,2,3,4,5,6,7], ndmin = 5)
print(e.ndim)
print('\n\n\n')
print("================SLICING ARRAYS================")
f = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(f[0, 2]) #second element from first array
print(f[0, [1,3]]) #from second element to 4th element on the first array
print(f[0:2,2]) #from both arrays take the 3rd element on each one
print(f[0,0:4:2]) #print any other element from frist array from beginning to the end