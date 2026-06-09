
# 1. Import Libraries

import pandas as pd
import matplotlib.pyplot as plt

# 2. Load Dataset

df = pd.read_excel("OPS_Division.xlsx")

# 3. Basic Data Exploration

print("Dataset Shape:", df.shape)
print(df.info())

# 4. Annual Thefts Reported

annual_thefts = df.groupby("Year").size()

plt.figure(figsize=(10,6))
annual_thefts.plot(kind="line", marker="o")
plt.title("Annual Thefts Reported")
plt.xlabel("Year")
plt.ylabel("Number of Thefts")
plt.grid(True)
plt.savefig("visualizations/annual_thefts.png")
plt.close()

# 5. Recovery Rate

recovery = df["Recovered"].value_counts()

plt.figure(figsize=(7,7))
plt.pie(recovery,
        labels=recovery.index,
        autopct="%1.1f%%")
plt.title("Recovery Rate")
plt.savefig("visualizations/recovery_rate.png")
plt.close()

# 6. Impacted Wards

top_wards = df["Ward"].value_counts().head(10)

plt.figure(figsize=(19,9))
top_wards.sort_values().plot(kind="barh")
plt.title("Top 10 Most Impacted Wards")
plt.xlabel("Number of Thefts")
plt.savefig("visualizations/impacted_wards.png")
plt.close()

print("Analysis Complete!")