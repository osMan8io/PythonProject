import pandas as pd

data = {
    'name': ['Ali', 'Aygul', 'Kasim'],
    'math': [80, 90, 70],
    'uyghurche': [75, 85, 60],
    'science': [90, 100, 65]
}

df = pd.DataFrame(data)
print(df)
print("*"*17)

# new column creation
df['average'] = df[['math', 'uyghurche', 'science']].mean(axis=1)

# finding the best student
def get_greade(avg):

    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    else:
        return 'D'

df['greade'] = df['average'].apply(get_greade)
print(df)
