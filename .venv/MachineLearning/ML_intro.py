import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

data = {
    'Day': list(range(1, 61)), # from day 1 to day 60
    'Sales': [120, 135, 140, 128, 155, 160, 148, 172, 180, 165,
              190, 195, 210, 205, 220, 230, 225, 240, 255, 248,
              270, 280, 265, 290, 300, 310, 305, 325, 340, 330,
              355, 360, 375, 380, 395, 410, 405, 430, 445, 440,
              440, 475, 480, 495, 510, 520, 515, 540, 555, 550,
              580, 595, 610, 620, 635, 650, 645, 670, 685, 700]
}

df = pd.DataFrame(data)
print('First 10 days:')
print(df.head(10))
print('\nLast 10 days:')
print(df.tail(10))

# creating a graphic by using linearregression
plt.figure(figsize=(14, 7))
plt.scatter(df['Day'], df['Sales'], color='deepskyblue', s=80, label='Real Sales 60 days')
plt.title('60 - days sales of shop A')

plt.xlabel('Day', fontsize=16)
plt.ylabel('Numbers of products sold', fontsize=16)

plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# Model creation
# step one ''we have to decide what we teach to the model first'' and we mark it as (X) rightfully naming convention is = feature
# that is what we provide to the model and (Y)result is what we expect from the model

# prepare data for machine learning
X = df[['Day']] # feature  (what we provide to the machine) -> only the days(as numbers) NOTE: we call it ''input'' in NEURAL NETWORK
y = df['Sales'] # target (what we expect from the machine) -> sales amount NOTE: we call it ''output'' in NEURAL NETWORK

# the most common naming convention is: (model) known as best practice
# useCase of LinearRegression(): case one = when there is an X and Y, case two = when the data has a relation with time
model = LinearRegression() # model creation
model.fit(X, y)
# predict sales for upcoming seven days (day 61-67)
future_days = np.array([[61], [62], [63], [64], [65], [66], [67]])
predicted_sales = model.predict(future_days)

print("\n=== Next Week's Sales Forcast ===")
for i in range(7):
    print(f"Day: {61+i} -> Predicted Sales: {int(predicted_sales[i])} items")

plt.figure(figsize=(15, 8))
# pass real sales
plt.scatter(df['Day'], df['Sales'], color='deepskyblue', s=80, label='Past 60 days (real)')
# the line the machine learned
plt.plot(df['Day'], model.predict(X), color='red', linewidth=4, label='Trained line learned by machine')
# future forcast
plt.scatter(future_days, predicted_sales, color='gold', s=200, edgecolors='black', label='Next week forecast', zorder=5)
plt.title('Machine Learning Sales Forecast - Past + Future', fontsize=24)
plt.xlabel('Day', fontsize=18)
plt.ylabel('Sales (items)', fontsize=18)
plt.legend(fontsize=14)
plt.grid(True, alpha=0.3)
plt.show()
