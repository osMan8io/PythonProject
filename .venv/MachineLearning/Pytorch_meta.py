# pytorch machine/deepLearning framework from meta best choice for python
import torch
import torch.nn as nn
import torch.optim as optim

# build model
model = nn.Linear(1, 1)

# loss optimizer
criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)

# create data
X = torch.tensor([[1.], [2.], [3.], [4]])
y = torch.tensor([[2.], [4.], [6.], [8.]])

# training model
for epoch in range(200):
    optimizer.zero_grad()
    output = model(X)
    loss = criterion(output, y)
    loss.backward()
    optimizer.step()

print(model(torch.tensor([[5.]])))



