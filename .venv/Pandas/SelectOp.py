import pandas as pd



# data
data  = {
    'name': ['Osman', 'Alim', 'Selim'],
    'age': [27, 39, 20],
    'city': ['Urumqi', 'Hotan', 'Turpan']
}

# data frame creation
df = pd.DataFrame(data)
print(df)
print("-"*30)
df.index = ['a', 'b', 'c'] # customize index. NOTE: best usage for security and simple object creation
print(df)
print("-"*30)
# loc usage: self created index
print(df.loc['a'])
print("-"*30)
print(df.loc[['b', 'c']]) # NOTE: don't forget to use two square brackets, when there is two objects
print("-"*30)

# iLoc most common to use can create index even if there is no index
print(df.iloc[0])
print("-"*30)
print(df.iloc[0, 2])
print("-"*30)
print(df.iloc[[0, 2]])
print("-"*30)
print(df.iloc[0:3])
print("-"*30)

# load data
# tatinc = pd.read_csv("titanic.csv") # every data starts with index 0
# print(tatinc)
