import pandas as pd

df = pd.read_csv("dataset_fake/train.csv")   # change if your file name differs

print("shape:", df.shape)
print()
print("dtypes:")
print(df.dtypes)
print()
print("first 3 rows:")
print(df.head(3))
print()
print("missing values:", df.isna().sum().sum())
print()
print("class counts (last column):")
print(df.iloc[:, -1].value_counts())