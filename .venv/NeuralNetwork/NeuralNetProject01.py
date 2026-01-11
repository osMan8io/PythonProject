import tensorflow as tf
from tensorflow.keras import layers, models

# step two -> model building
model = models.Sequential([
    layers.Dense(128, activation='relu', input_shape=(784,)), # input layer
    layers.Dropout(0.2),
    layers.Dense(10, activation='softmax') # output layer
])

# model refining
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# this part of the code is the most important part, because these two lines transmit datas to neuron think it as a neuron gate.
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = x_train.reshape(-1, 784).astype('float32') / 255.0 # by image training we have to divide two times by 255.0

# model training
model.fit(x_train, y_train, epochs=5, batch_size=32)

# accuracy
test_loss, test_acc = model.evaluate(x_test.reshape(-1, 784) / 255.0, y_test)
print(f'Right accuracy: {test_acc * 100:.2f}%')

