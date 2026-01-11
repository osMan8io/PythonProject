import numpy as np
import pandas as pd
from click.core import batch

# numpy is the most powerful calculating library in python.

# scalar:   single number 2,2 999999, 2.6 = 0D

# vector:   distance, direction, start, end = 1D
vec = np.array([1, 2, 3]) # every square bracket means one set of element
print(vec)
print("*"*17)

# matrix:   row, column = 2D
matrix_2x3 = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix_2x3)
print("*"*17)

# array:    1D, 2D, 3D = array
vector_1d = np.array([1, 2, 3, 4, 5]) # 1D array
matrix_2d = np.array([[1, 2, 3], [4, 5, 6]]) # 2D array
cube_3d = np.array([[[1, 2], [4, 5]], [[5, 6], [7, 8]]]) # 3D array

# tensor examples
scalar_tensor = np.array(9) # 0D (scalar) tensor
vector_tensor = np.array([2, 3, 4, 5]) # 1D (vector) tensor
matrix_tensor = np.array([[1, 2], [3, 4]]) # 2D (matrix) tensor

# tensor_3d = np.array([[[1, 2, 3]
#                        [4, 5, 6]],
#                       [[7, 8, 9],
#                        [10, 11, 12]]]) # 3D tensor

batch_of_images = np.random.rand(32, 64, 54,3) #RGB  red, green, black = 4D

# operations
a = np.array([1, 2, 3]) # vector
b = np.array([4, 5, 6]) # vector
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)
print("*"*17)

a = np.array([[1, 2, 3], [4, 5, 6]]) # matrix
b = np.array([[7, 8, 9], [10, 11, 12]]) # matrix
print(a + b)
print(a.shape)
print(a.size)
print(a.dtype)
print("*"*17)
np.zeros((5, 5)) # all zeros
np.ones((5, 5))
np.eye(5)
np.random.randn(5, 5)