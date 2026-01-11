import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Norm, Normalization, orthoNormalization
# Q = orthoNormalization, R = upperTriangular
# basic (1,1,0), (0,-1,0)

a = np.array([[1, 1], [1,-1], [0, 0]])
q, r = np.linalg.qr(a)

# we use this type of normalizations for make vectors length close to one, when normal "normalization" not works!
# if we don't normalize it this way some parts of the data will be effected in a bad way
# after normalizing the data in this way, we cann normalize it in normal way
print("Q Ortho Normalization: ")
print(q)

print("R Upper Triangular: ")
print(r)

v1 = np.array([1, 1, 0])
v2 = np.array([0, 1, 1])

print(np.dot(v1, v2)) # we use .dot(vectorName, vectorName) to multiply vectors
print('*'*17)

# we use this approach for finding the similarity of two different elements/things!
# i.g: there is two different dogs one(Pitbull) one(Golden) but at the end both are dogs
e1 = v1 / np.linalg.norm(v1)
print(e1)
proj = np.dot(v1, v1) * e1
u2 = v2 - proj # this code takes only the uniqueness of the element and subtract the similarities
print(u2)
print('*'*17)

A = np.array([[1, 0], [1,1], [0, 1]])
Q, R = np.linalg.qr(A)
print("Q Ortho Normalization: ")
print(Q)
print(np.dot(Q[:, 0], Q[:, 1]))
print('*'*17)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.quiver(0,0, 0, 1, 1, 0, label='v1')
ax.quiver(0,0, 0, 0, 1, 1, label='v2')

ax.quiver(0, 0, 0, Q[0, 0], Q[1, 0], Q[2, 0], label='e1 (ortho normalization)')
ax.quiver(0, 0, 0, Q[0, 1], Q[1, 1], Q[2, 1], label='e2 (ortho normalization)')

ax.legend()
plt.show()

