import numpy as np

# scalar, vector, matrix, operations, norm, normalization, orthonormalization(creates angles(90%) from giving vector)
# Transpose, Trace, inverse matrix, determinant

# Transpose: turns matrix's rows in to columns
v = np.array([1, 2, 3]) # 1 dimensional = vector
print(v.T)
print('*'*17)

m = np.array([[1], [2], [3]])
print(m)
print(m.T)
print('*'*17)

# first elements are rows, second elements are columns
a = np.array([[1,2], [3,4]])
print(a)
print(a.T)
print('*'*17)

# Trace: it is the sums of diagonal elements
t = np.array([[4,2], [3,7]])
print(t)
print(t.trace())
print('*'*17)

# Inverse Matrix: its goal is to make the matrix closer possible to one
im = np.array([[1,2], [3,4]])
print('Before inverse: ',im)

im_inverse = np.linalg.inv(im)
print('After inverse: ',im_inverse)
print('*'*17)


