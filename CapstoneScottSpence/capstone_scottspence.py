import pandas as pd

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_finance.csv"   # ← your dataset's file
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────
df.columns = df.columns.str.lower().str.replace(" ", "_") # standardizes the column names 

df = df.dropna(subset=["application_date"]) # dropped rows that did not contain application date

df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce")