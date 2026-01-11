from itertools import groupby

import pandas as pd

s = pd.Series([10, 20, 30], name='numbers') # can show row
print(s)

data = {
    'name': ['John', 'Emma', 'Mike'],
    'age': [20, 30, 40]
}

fd = pd.DataFrame(data) # DataFrame can show column and row
print(fd)
print('*' * 17)

# read function
df = pd.read_csv('titanic.csv')

# most used df functions
print(df.head()) # reads till index 4(from index 0 to 4)
print('*' * 17)
print(df.info()) # shows all information in data
print('*' * 17)
print(df.describe()) # describes data in multiple ways like: mean, median, max, min....
print('*' * 17)

name = df['Name']
print(name)
print('*' * 17)

filter_age = df[df['Age'] > 30]
print(filter_age)
print('*' * 17)

# file saving
name.to_csv('name.csv', index=False)

name_age = df.groupby('Name')['Age'].mean()
print(name_age)
print('*' * 17)

filter_age.to_excel('filtered_age.xlsx', sheet_name='greater than 30', index=False)

filter_age_children = df[df['Age'] < 3]
print(filter_age_children)
filter_age_children.to_json('filtered_age_children.json', orient='records', lines=True)
print('*' * 17)

# file reading
xdf = pd.read_excel('filtered_age.xlsx')
print(xdf)
print('*' * 17)

jdf = pd.read_json('filtered_age_children.json', lines=True)
print(jdf)
print('*' * 17)
