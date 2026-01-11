# KNN -> we declare a point, then it takes the nearest neighbor/element from that point
# use_case: classification, filtering f.g bad words like: f*,s*,b* collect them as trash
# formula: d(x,y) = _/sum(x-y)**2
import numpy as np
from sklearn.neighbors import KNeighborsClassifier

X = np.array([[1], [2], [4], [6]]) # input feature (study hours)
y = np.array([0, 0, 1, 1]) # Label true/false

model = KNeighborsClassifier(n_neighbors=3) # (n_neighbors=3) = find the nearest 3 neighbors based on the given point (K=3)
model.fit(X, y)

new_student = [[3]]

prediction = model.predict(new_student)
print(prediction)

# raw data
x = np.array([[0.5, 20], [0.7, 25], [3.0, 40], [3.5, 45], [0.6, 22], [2.8, 38]])
Y = np.array(['Bird', 'Bird', 'Rodent', 'Rodent', 'Bird', 'Rodent'])

# train KNN
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(x, Y)

new_animal = [[1.0, 30]]
predict = knn.predict(new_animal)
print(predict)

# old way to declare X: scaler = StandardScaler(), X_scaled = scaler.fit_transform(X)


