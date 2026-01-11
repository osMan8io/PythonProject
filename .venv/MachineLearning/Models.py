# Collect data -> Clean Data -> Extract Feature -> Chose Model -> Train Model -> Evaluate Data-> Predict
# y = wx + b:  W(weight) b(base)
# Supervise Learning (Labeled Data) -> Classification (Email -> spam/not spam)
# Classification models: LogisticRegression, KNN, SVM, DecisionTree, RandomForce
# Regression models: LinearRegression, Ridge, Lasso.
# NOTE: our majors are -> C = LogisticRegression and KNN, R = LinearRegression

# y = wx + b lose Function MSE = (1/n)sum(y - y_)2
import numpy as np
from sklearn.linear_model import LinearRegression

# Supervised Learning
# Training data (X = input, y = Label)
X = np.array([[1], [2], [3], [4]])
y = np.array([2, 4, 6, 8])

model = LinearRegression() # create model
model.fit(X, y) # train model

prediction = model.predict([[5]])
print(prediction)

# Unsupervised Learning methods: Clustering, Dimensionality Reduction
# Models: K-means, Hierarchical Clustering, PCA, Autoencoder

# K-means = minSum(x - u)2
from sklearn.cluster import KMeans

X = np.array([[1,2], [1,4], [1,0], [10,2], [10,4], [10,0]])

kmeans = KMeans(n_clusters=2) # create model
kmeans.fit(X) # train model

print(kmeans.labels_)
