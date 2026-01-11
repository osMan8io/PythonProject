# Decision Tree: easy to understand, easy to visualize, don't have to normalize
# Good to know: it won't be efficient, if there are so many branches. Example -> to many if statements
# Best case of usage: small data

# step one -> import the necessary Libraries
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier

# step two -> invoke data/create dataset
data = {
    'study_hours': [2, 5, 1, 6],
    'attendance': [60, 80, 50, 90],
    'pass': [0, 1, 0, 1]
}

# step three -> separate Feature(X) and Label(y)
# if we create the data by ourselves we have to convert it to DataFrame(df)
df = pd.DataFrame(data)
X = df[['study_hours', 'attendance']]
y = df['pass']

# step four -> build model/create model
model = DecisionTreeClassifier()

# step five -> train the model
model.fit(X, y)

# step six -> test/train/evaluate the data = test prediction
prediction = model.predict([[4, 70]])
print(prediction) # 1 = pass, 0 = fail

# Good to know: the output refers to only a probability based on specific dataset!
# difference between LogisticRegression: by LogisticRegression = event A effects/creates event B
# difference between LogisticRegression: by DecisionTree = there are many events that effects each-other and creates new one (a + b + c + d) = e

