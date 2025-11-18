import numpy as np

A = np.array([[2,-3,1],[-2,-1,4],[0,2,2]])
B=np.array([[3,-2,1],[1,-1,2],[-2,2,0]])

matrix=A@B
print(matrix)

C = np.array([[2,-3,1],[3,1,1],[-1,-2,-1]])
d= np.array([2,-1,1])

x,y,z = np.linalg.solve(C,d)
print((x,y,z))

E = np.array([[2,3],[-2,0]])
F = np.array([[1,-2],[3,1]])
resta = 4*E - F
print()
print(resta)

G = np.array([3,-1,2])
H = np.array([0,-1,1])

dot_product = np.dot(G,H)

magnitud_G = np.linalg.norm(G)
magnitud_H = np.linalg.norm(H)

cos_theta = dot_product / (magnitud_G * magnitud_H)

cos_theta = np.clip(cos_theta, -1.0, 1.0)

angel_radiang = np.arccos(cos_theta)

angel_degrees = np.degrees(angel_radiang)

print(angel_degrees)

L = np.array([-2,-3,0,5,1])
print(np.linalg.norm(L)**2)