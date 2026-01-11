# RandomForest = a forest of decisionTree means:
#   -think it like voting there are many regions after all the voting process the votes gaters to one place to make one correct decision
# use_case: to take sample i.g: by grouping the data then taking as many samples as we need from it, then make a decision
#   -it can also show us which research-object(feature X) is the most important, we use it most of the time for nonLinear and mid/large datas
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# step one -> dataset
X, y = load_iris(return_X_y=True)

# step two -> train & test
# 30% of data will be used for testing, 42 elements will be used as input in every training time
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# step three -> build model
model = RandomForestClassifier(n_estimators=100, random_state=42)
#                   n_estimators=100 means 100 decisionTrees = one forest

# step four -> train model
model.fit(X_train, y_train)

# step five -> predict
y_pred = model.predict(X_test)

# step six -> accuracy check
print('Accuracy: ', accuracy_score(y_test, y_pred))
# accuracy is 100% because alot of people have used this database so many times

