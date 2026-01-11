# SVM = (support_vector_machine) a strong algorithm in machine learning
# use_case: for classification problems and group the data in minimum two or more groups, and best choice for small dataset/higher dimensional datasets
# Good to know: can't visualize
import pandas as pd
from sklearn.svm import SVC

# step one -> create/invoke data
data = {
    'study_hours': [2, 6, 3, 7],
    'score': [40, 85, 50, 90],
    'pass': [0, 1, 0, 1]
}
df = pd.DataFrame(data) # have to be DataFramed!!!

# step two -> separate Feature & Label
X = df[['study_hours', 'score']]
y = df['pass']

# step three -> create/build model
model = SVC(kernel='linear')

# step four -> train model
model.fit(X, y)

# step five -> predict
result = model.predict([[5, 70]])
print(result)


