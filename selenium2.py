import pandas as pd

# Read the tab-separated file
df = pd.read_csv("sih2025_ps.txt", sep="\t")

# Drop the unwanted columns
df = df.drop(columns=["PS Number", "Submitted Idea(s) Count"])

# Save to Excel
df.to_excel("sih2025_problem_statements_all.xlsx", index=False)

print(f"✅ Saved {len(df)} rows to sih2025_problem_statements_clean.xlsx (without PS Number & Submitted Count)")
