# RNN: we use it for timely-effected(ordered/sorted numbers) datas, voice cloning, face id,
# LSTM: child of RNN it has memory means: it can learn many times with same and small dataset
# input(t) -> hidden(t-1) -> hidden(t) -> output(t)
# hidden(t-1) means: if the data not enough it can go back to input layer and-then continues to learn
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import SimpleRNN, Dense

# create dataset
X = np.array([
    [[1], [2], [3]], # expected output = 4
    [[2], [3], [4]], # expected output = 5
    [[3], [4], [5]]  # expected output = 6
])
y = np.array([4,5,6])

# build model
model = Sequential([
    #                   step count of learning process
    SimpleRNN(10, input_shape=(3,1)),
    Dense(1)
])

# compile model
model.compile(optimizer='adam', loss='mse')

# train model
model.fit(X, y, epochs=2000)

# prediction: 4,5,6 -> ?
result = model.predict(np.array([[[4],[5],[6]]]))
print(result)

