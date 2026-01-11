import pandas as pd


data = {
    'name': ['John', 'Emma', 'Donald', 'Mike', 'John', None],
    'age': [23, '18', 21, 25, 23, 40],
    'city': ['Paris', 'London', 'PAris', 'Berlin', 'Paris', 'new York'],
}

df = pd.DataFrame(data)
print(df)
print("*"*17)

# missing value check
print(df.isnull().sum()) # meaning: give me sum of all the none valued columns.
print("*"*17)

# filling the none value with mean value of the data
# df['age'] = df['age'].fillna(df['age'].mean())
print(df['age'])
print("*"*17)

print(df['name'])
print("*"*17)

# when we don't know what data to fill, filling 'Unknown' is the best practice because we don't use strings mean value, and it's not that important.
df['name'] = df['name'].fillna('Unknown')
print(df['name'])
print("*"*17)

# deleting none valued data in simple/bad way.
df = df.dropna()
print(df)
print("*"*17)

# removing duplicated value Note: it removes if there is duplicated values in different columns all the data should be duplicated in order to remove it.
df = df.drop_duplicates()
print(df)
print("*"*17)

# customizing data type
df['age'] = df['age'].astype(int)
print(df['age'])
print("*"*17)

# text standardizing newer version (.str.lower()/.str.upper())
df['city'] = df['city'].str.strip().str.upper()
print(df['city'])
print("*"*17)

df['city'] = df['city'].str.strip().str.lower()
print(df['city'])
print("*"*17)

# column renaming
df = df.rename(columns={'name':'student_name', 'age': 'student_age', 'city':'city_name'})
print(df)
print("*"*17)

# threshold = len(df) * 0.05