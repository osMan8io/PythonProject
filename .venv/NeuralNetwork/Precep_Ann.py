import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Perceptron
# X = np.array([[0,0], [0,1], [1,0], [1,1]])
# w = np.array([1,1])
# b = -1.5
#
# def step(z):
#     return 1 if z >= 0 else 0
#
# for x in X:
#     z = np.dot(x, w) + b
#     print(x, '->', step(z))

model = Sequential([Dense(8, input_shape=(2,), activation='relu'),Dense(1, activation='sigmoid'),])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

X = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([0,1,1,0])

model.fit(X, y, epochs=1000, verbose=0)
print(model.predict(X))

