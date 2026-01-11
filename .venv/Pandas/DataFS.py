# topics DataFrame & Series

import pandas as pd # Note: most common name convention is pd
print("Pandas is successfully imported!")


# DataFrame creation, Note: most common name convention is df and it is 2 denominational data
data = { # be careful with "," separation
    'name': ['amat', 'samat', 'alim'],
    'age': [27, 29, 39],
    'city': ['Urumqi', 'Hoten', 'Kashgar'],
    'job': ['web developer', 'data engineer', 'ml engineer'],
}

print(data)
print("***"*20)

df = pd.DataFrame(data)
print(df)
print("***"*20)

# new_name = df["name", "age", "salary"]
# print(new_name)
# print("***"*20)

# phone_numbers = df["phone-number"]


# Series creation, Note: it's 1 denominational data
# ages = pd.Series(data[25, 40, 70, 60], name='age')
# print(ages)
# print("***"*20)

