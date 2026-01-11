import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# step one -> finding the point(row) and dimension(column)
# step two -> finding the central-value(mean-value), sum of every element -> divide n(elements) time
# step three -> finding the average-number(x) of every row, subtract that number from every element

# example: 100 samples 5 features
np.random.seed(42) # input value for every learning process
X = np.random.rand(100, 5)

# step one -> standardize
scaler = StandardScaler()
X_std = scaler.fit_transform(X)

# step two -> apply PCA to reduce dimension to 3D
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X_std)

# step three -> check explained variance
print('Explained variance ratio per component: ', pca.explained_variance_ratio_)
print('Total variance preserved: ', np.sum(pca.explained_variance_ratio_)) # new X value = (100, 3)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(X_pca[:, 0], X_pca[:, 1], X_pca[:, 2], alpha=0.7)
ax.set_xlabel('PC1')
ax.set_ylabel('PC2')
ax.set_zlabel('PC3')
plt.title('5D Data Reduced to 3D with PCA')
plt.show()

