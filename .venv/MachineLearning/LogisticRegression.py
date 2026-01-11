# Logistic Regression -> one of classification algorithm probability binary outcome 0 or 1 = 0-1
# use_case: is the Email spam or not, is the person sick or healthy = (YES/NO)
# z = wx + b,  Q(z)= 1/(1+e^(-z)),  p(y=1|x) = Q(wx+b), if > 0.5 class -> 1 = true else 0 = false

import numpy as np
from sklearn.linear_model import LogisticRegression
import math

# X feature (study hours)
X = np.array([[1], [2], [3], [4], [5]]) # input

# y labels (1 = pass, 0 = fail)
y = np.array([0, 0, 0, 1, 1]) # correct answer/label

model = LogisticRegression()
model.fit(X, y)

print(model.coef_)
print(model.intercept_)

proba = model.predict_proba([[3]])
print(proba) # result = two borders one for maximum one for minimum

prediction = model.predict([[3]])
print(prediction)

# Q(z)= 1/(1+e^(-z))
z = model.coef_[0][0] * 3 + model.intercept_[0]
sigmoid = 1/(1+ math.exp(-z))
print(sigmoid)


