import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN # by DBSCAN we don't need to give k-point manually
from sklearn.neighbors import NearestNeighbors

# step one -> create data
X = np.random.rand(300, 2)

# step two -> build model
db = DBSCAN(eps=0.8, min_samples=5)
# eps=0.8 means: distance set to the nearest element/neighbor
# min_samples=5 means: there should be minimum 5 element in that distance(eps=0.8) including itself

labels = db.fit_predict(X)

# step three -> create graph
plt.scatter(X[:, 0], X[:, 1])
# plt.show()

x = np.array([
    [0.1, 0.1],
    [0.11, 0.1],
    [0.09, 0.1],
    [0.1, 0.11],
    [0.1, 0.9],
    [0.8, 0.8]
])

db = DBSCAN(eps=0.5, min_samples=5)
label = db.fit_predict(x)

# print(label)

neighbors = NearestNeighbors(n_neighbors=5)
neighbors_fit = neighbors.fit(x)
distances, indices = neighbors_fit.kneighbors(x)
distance = np.sort(distances[:, -1])

print(distance)


