import numpy as np

a = np.array([1,2,3])
b = np.array([0.5, 1, 1.5])

print(np.dot(a, b)) # dot(w,x) = a[0] x b[0] + a[1] x b[1] + a[2] x b[2]

coef = np.array([[3, 1], [1, 3]])
dep = np.array([9, 0])
ans = np.linalg.solve(coef, dep)

print(ans)

print(3 * ans[0] + ans[1])
print(1 * ans[0] + 3 * ans[1])

