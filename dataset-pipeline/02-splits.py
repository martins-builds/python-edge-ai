import pandas as pd

parts = {name: pd.read_csv(f"dataset_fake/{name}.csv") for name in ["train", "val", "test"]}

for name, df in parts.items():
    print(name, df.shape)
    print(" labels:", df["label"].value_counts().to_dict())
    print(" sessions:", sorted(df["session"].unique()))
    print()

train_sessions = set(parts["train"]["session"])
for name in ["val", "test"]:
    shared = train_sessions & set(parts[name]["session"])
    print(f"sessions shared by train and {name}:", sorted(shared))