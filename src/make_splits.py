import csv
import pandas as pd
from sklearn.model_selection import train_test_split

RAW_PATH = "data/raw/SMSSpamCollection"
OUT_DIR = "data/processed"
SEED = 42

# 1. Load (same settings as Day 1)
df = pd.read_csv(RAW_PATH, sep="\t", header=None,
                 names=["label", "text"], quoting=csv.QUOTE_NONE)

# 2. Turn labels into numbers: ham = 0, spam = 1
df["label"] = (df["label"] == "spam").astype(int)

# 3. Remove duplicate messages
before = len(df)
df = df.drop_duplicates(subset="text").reset_index(drop=True)
print(f"Removed {before - len(df)} duplicates -> {len(df)} messages")

# 4. Split: 70% train, 30% temp
train, temp = train_test_split(df, test_size=0.30,
                               stratify=df["label"], random_state=SEED)
# 5. Split temp in half: 15% val, 15% test
val, test = train_test_split(temp, test_size=0.50,
                             stratify=temp["label"], random_state=SEED)

# 6. Save
import os
os.makedirs(OUT_DIR, exist_ok=True)
for name, part in [("train", train), ("val", val), ("test", test)]:
    part.to_csv(f"{OUT_DIR}/{name}.csv", index=False)
    print(f"{name:5s}: {len(part):5d} rows | spam = {part['label'].mean():.1%}")