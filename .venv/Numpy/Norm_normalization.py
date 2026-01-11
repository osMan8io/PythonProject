# normalization is concept to turn a vector to a normal/acceptable form, and by using ready algorithm we find out the length of the vector
import numpy as np

# simple norm
x = np.array([3, 4])
norm_x = np.linalg.norm(x)
print(norm_x)
print("*"*17)

y = np.array([2, 4, 4])
norm_y = np.linalg.norm(y)
print(norm_y)
print("*"*17)

# normalization
e = x / norm_x
print(e)
print("*"*17)

i = y / norm_y
print(i)
print("*"*17)

# normalization check
norm_e = np.linalg.norm(e)
print(norm_e)
print("*"*17)