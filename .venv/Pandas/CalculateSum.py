import pandas as pd

titanic = pd.read_csv('titanic.csv')

print(titanic[['Age', 'Fare']].mean())
print("*"*17)
print(titanic[['Age', 'Fare']].median())
print("*"*17)
print(titanic[['Age', 'Fare']].mode())
print("*"*17)

print(titanic.describe())
print("*"*17)
# print(titanic[['Age', 'Fare']].describe())
print("*"*17)

dataFrame_agg = titanic.agg(
    {
        'Age': ['min', 'max', 'median', 'mean'],
        'Fare': ['min', 'max', 'median', 'mean'],
    }
)

print(dataFrame_agg)
print("*"*17)

print(titanic.groupby('Sex')['Age'].mean())
print("*"*17)

print(titanic.groupby(['Sex', 'Pclass'])['Fare'].mean())
print("*"*17)

print(titanic['Pclass'].value_counts())
print("*"*17)

