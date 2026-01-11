import numpy as np
from sqlalchemy.sql.coercions import expect

# Transpose: turns rows in to columns of a matrix, NOTE: row = n, column = dimension
A = np.array([[1,2,3],[4,5,6]])
A_transpose = A.T   # A_transpose = np.transpose(A)
print(A_transpose)
print('*'*17)

# Trace: finds sum of diagonals
B = np.array([[1,2,3],[4,5,6], [7,8,9]])
B_trace = np.trace(B)   # B_trace = np.sum(np.diag(b))
print(B_trace)
print('*'*17)

# Inverse: reversion of matrix
C = np.array([[4,7],[2,6]])
C_inv = np.linalg.inv(C)
print(C_inv)
I = np.dot(C, C_inv)
print(I)
print('*'*17)

# Determinate: finding D point of the matrix
# NOTE: if the D-point of matrix = 0, then it means there is no reverse matrix of that one
#       if it's > 0 means it will be keeping its direction as same, we will use it in order to vectorization
D = np.array([[3,8], [4,6]])
D_det = np.linalg.det(D) # 3 x 6 - 8 x 4 = -14
print(D_det)
print('*'*17)

# Equations: first approach: 2x + y=5 second approach: x - 3y=-4
E = np.array([[2,1], [1, -3]])
q = np.array([5, -4])
equ = np.linalg.solve(E, q) # x = np.dot(np.linalg.inv(E),b)
print(equ)
print('*'*17)

# Eigenvalues
E = np.array([[4,-2], [1,1]])
eigenvalues, eigenvectors = np.linalg.eig(E)
print(eigenvalues)
print(eigenvectors)
print('*'*17)

for i in range(len(eigenvalues)):
    v = eigenvectors[:, i]
    lamda = eigenvalues[i]
    result = np.dot(E, v)
    expected = lamda * v
    print(np.allclose(result, expected))

