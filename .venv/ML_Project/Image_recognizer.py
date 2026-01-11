import os
import numpy as np
import cv2
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Activation
from tensorflow.keras.utils import to_categorical

# reorder
IMG_SIZE = 64
DATA_DIR = 'data' # data/rabbit + data/chicken
CLASSES = ['chicken', 'rabbit']

EPOCHS = 15
BATCH_SIZE = 32

# import data
print('Loading data...')
data = []
labels = [] # to prevent undefined data error we give '[]'

for idx, cls in enumerate(CLASSES):

    path = os.path.join(DATA_DIR, cls)

    if not os.path.exists(path):
        print(f'Path not found {path}')
        continue

    for img_name in os.listdir(path):
        img_path = os.path.join(path, img_name)
        img = cv2.imread(img_path)

        if img is None:
            print(f'Image not found {img_path}')
            continue

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        data.append(img)
        labels.append(idx)

if len(data) == 0:
    print(f'No images found at {DATA_DIR}')
    exit()

data = np.array(data)
labels = np.array(labels)

# mixing/shuffle data: in order to better training the model
idx = np.arange(len(data))
np.random.shuffle(idx)
data = data[idx]
labels = labels[idx]

split = int(len(data) * 0.8)
x_train, x_val = data[:split], data[split:]
y_train, y_val = labels[:split], labels[split:]

# one-hot
y_train = to_categorical(y_train, len(CLASSES))
y_val = to_categorical(y_val, len(CLASSES))

model = Sequential([

    Conv2D(32, (3, 3), padding='same', input_shape=(IMG_SIZE, IMG_SIZE, 3)),
    Activation('relu'),
    MaxPooling2D(pool_size=(2, 2)),

    Conv2D(64, (3, 3), padding='same', input_shape=(IMG_SIZE, IMG_SIZE, 3)),
    Activation('relu'),
    MaxPooling2D(pool_size=(2, 2)),

    Conv2D(128, (3, 3), padding='same', input_shape=(IMG_SIZE, IMG_SIZE, 3)),
    Activation('relu'),
    MaxPooling2D(pool_size=(2, 2)),

    Flatten(),
    Dense(128, activation='relu'),
    Dense(len(CLASSES), activation='softmax')

])

model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
model.summary()

model.fit(x_train, y_train, batch_size=BATCH_SIZE, epochs=EPOCHS, validation_data=(x_val, y_val), verbose=1)
model.save('rabbit_chicken.h5')

print('rabbit_chicken.h5: model saved')

