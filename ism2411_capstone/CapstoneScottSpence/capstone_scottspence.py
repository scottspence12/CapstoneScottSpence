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

df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce") # gets rid of bad applications dates

df["loan_amount"] = df["loan_amount"].str.replace("$", "", regex=False) # removes dollar signs on loan amount
df["loan_amount"] = df["loan_amount"].str.replace(",", "", regex=False).astype(float)  # removes commas for loan amount

df["profit"] = df["profit"].str.replace("$", "", regex=False) # removes dollar sign for profit column
df["profit"] = df["profit"].str.replace(",", "", regex=False).astype(float) # removes commas for profit column

# df.info() # checked that the dtype for loan amount changes to float64 instead of str
# print(df.head()) # checked that new head has changes

# i am keeping the negative profit values because they represent money lost

print(df.describe()) # to check the mins and max's
# pd.set_option("display.max_columns", None) # so i could see all columns to filter out impossible values

df = df[df["employees"] != 9999] # employees had placeholder value of 9999

# print(df.isnull().sum())

df["region"] = df["region"].fillna("Unknown") # filled in missing region values with "Unknown"
df["credit_score"] = df["credit_score"].fillna(df["credit_score"].median()) # filled in missing credit score values with median value of credit score

df["industry"] = df["industry"].str.strip().str.title() #standardizes spelling and structure
print(df["industry"].value_counts()) 

df["industry"] = df["industry"].replace({      # replaces the missspellings of restaurants and construction
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

df = df.drop_duplicates()
print("Clean shape:", df.shape) # removes the duplicates

df["revenue"] = df["loan_amount"] * (df["interest_rate"] / 100)  # profit in this scenario is the interest gained from loans
df["month"] = df["application_date"].dt.month 
df["quarter"] = df["application_date"].dt.quarter


print("\nDescriptive stats (clean):") # cleans data summary
print(df.describe())
print("\nRevenue by region:") # displays revenue by region
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTIONS ──────────────────────────────────────

# Question 1: Which industry generates the highest total loan revenue

q1 = df.groupby("industry")["revenue"].sum().reset_index()
q1 = q1.sort_values(by="revenue", ascending=False)
print("\nBusiness Question 1 : Total revenue by Industries")
print(q1)

# Question 2: What is the average interest rate and loan amount by industry
q2 = df.groupby("industry")[["interest_rate", "loan_amount"]].mean().reset_index()
q2 = q2.sort_values(by="interest_rate", ascending=False)
print("\nBusiness Question 2 : Average interest rate and loan amount by Industries")
print(q2)

# Question 3: What is the total and average loan amount funded by quarter
q3 = df.groupby("quarter").agg(
    total_loan_amount=("loan_amount", "sum"),
    average_loan_amount=("loan_amount", "mean"),
    loan_count=("loan_amount", "count")
).reset_index()
print("\nBusiness Question 3 : Total and average loan amount funded by quarter")
print(q3)

