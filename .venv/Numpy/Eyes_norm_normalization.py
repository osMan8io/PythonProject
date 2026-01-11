import numpy as np

# diagonal(eye) creation use-cases: AI, Rotation, Linear Algebra, syntax: I = ( .., ..., ...,)
e = np.eye(4)
print(e)
print("*"*17)

# triangular creation use-cases: algorithm, RRN LSTM-tri
tr = np.tri(4)
print(tr)
print("*"*17)

# zero matrix creation
zero = np.zeros((2, 3))
print(zero)
print("*"*17)

# one matrix creation
ones = np.ones((3, 2))
print(ones)

# degree -> radian
theta = np.radians(45) # 45%

# 2D rotation matrix
R = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta), np.cos(theta)]
])
print('Rotation Matrix: ')
print(R)

# vector(X, y) turning the matrix to vector
v = np.array([2,1])
v_rotated = R @ v # other choice to do same thing: np.dot(R,v)

print('Original Vector: ', v)

print('Rotated Vector: ', v_rotated)


