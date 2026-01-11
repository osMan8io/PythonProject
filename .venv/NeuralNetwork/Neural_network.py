import numpy as np

# create data
X = np.array([[1],[2],[3],[4]])
y = np.array([[2],[4],[6],[8]])

# initialize
w = np.random.randn()
b = 0
lr = 0.01 # speed of the learning process

for epoch in range(1000):

    y_pred = w * X + b
    loss = np.mean((y - y_pred)**2)

    dw = -2 * np.mean(X*(y - y_pred))
    db = -2 * np.mean(y - y_pred)

    w -= lr * dw
    b -= lr * db

print('w: ', w, 'b: ', b)

