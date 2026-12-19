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
print("class counts:")
print(df["label"].value_counts())
print()
print("sessions per class:")
print(df.groupby("label")["session"].nunique())
print()
print("split values:")
print(df["split"].value_counts())
print()
print(df[["ax_mean", "ax_std", "gz_band_2_10"]].describe().loc[["mean", "std", "min", "max"]])