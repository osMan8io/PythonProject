import tensorflow as tf
from tensorflow.keras import layers, models

# CNN model creation
model = models.Sequential([ #     convolutional layers
#       total filter count      size of filter's head,                     sharpness of image, 3=RGB
    layers.Conv2D(32, 3, 3, activation='relu', input_shape=(64, 64, 3)),
    layers.MaxPooling2D((2, 2)), # filter of the unfitted data, it takes the datas that not passed from first layer = side filter

    layers.Conv2D(64, 3, 3, activation='relu'),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(128, 3, 3, activation='relu'),
    layers.MaxPooling2D((2, 2)),

#   fully connected layers, think it as human DNA
    layers.Flatten(),
    layers.Dense(128, activation='relu'), # dense is also a layer connector 128 = number of neural
    layers.Dropout(0.5), # another way of saying don't use my 50% data
    layers.Dense(10, activation='softmax') # softmax = categorizer

])

# compile the model NOTE: we use it only in Neuralnetwork
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# model check
model.summary()

