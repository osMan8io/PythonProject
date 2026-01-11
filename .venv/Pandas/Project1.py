import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# simple machine learning project based on a year sales predict next 6 months sale

# data creation
data = {
    'month': list(range(1, 13)),
    'sales': [1200, 1250, 1280, 1320, 1350, 1400, 1450, 1500, 1520, 1550, 1600, 1650]
}

df = pd.DataFrame(data)

# Machine learning liner
X = df[['month']] # in machine learning uppercase x means training data best practice
y = df['sales']
model = LinearRegression()
model.fit(X, y) # fix means run

# predict
test_months = np.array (range(13, 19)).reshape(-1, 1)
prediction_sales = model.predict(test_months)

prediction_df = pd.DataFrame({'month': range(13, 19), 'sales': prediction_sales})
print(prediction_df)