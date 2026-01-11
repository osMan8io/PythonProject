# Tensorflow framework for Machine/Deep learning from Google best choice for other languages like (c++, java...)

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# step one -> set model
model = Sequential([
    Dense(1, input_shape=(1,))
])

model.compile(optimizer='sgd', loss='mse')

# step two -> create data
X = np.array([[1], [2], [3], [4]])
y = np.array([[2], [4], [6], [8]])

model.fit(X, y, epochs=200,)
print(model.predict(np.array([[5]])))


