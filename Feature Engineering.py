import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer

df = pd.DataFrame({
    'age': [23, 45, 31],
    'salary': [50000, 80000, 60000],
    'city': ['NY', 'LA', 'NY']
})

num_cols = ['age', 'salary']
cat_cols = ['city']

preprocessor = ColumnTransformer([
    ('num', StandardScaler(), num_cols),
    ('cat', OneHotEncoder(), cat_cols)
])

X = preprocessor.fit_transform(df)
print(X.toarray())
