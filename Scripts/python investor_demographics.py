import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Example dataset: replace with your actual investor demographics
data = {
    "AgeGroup": ["20-30","20-30","20-30","30-40","30-40","40-50","40-50","50-60","50-60","60+"]*5,
    "SIPAmount": [2000,2500,1800,3000,3200,4000,4200,5000,4800,3500]*5,
    "Gender": ["Male","Female","Male","Male","Female","Male","Female","Male","Female","Male"]*5
}

df = pd.DataFrame(data)

# -----------------------------
# 1. Age group distribution pie chart
age_counts = df["AgeGroup"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(age_counts, labels=age_counts.index, autopct="%1.1f%%", startangle=90, colors=sns.color_palette("pastel"))
plt.title("Investor Age Group Distribution")
plt.show()

# -----------------------------
# 2. SIP amount box plot by age group
plt.figure(figsize=(8,6))
sns.boxplot(
    x="AgeGroup",
    y="SIPAmount",
    hue="AgeGroup",   # optional, if you want each box colored
    data=df,
    palette="Set2",
    dodge=False,
    legend=False
)
plt.title("SIP Amount Distribution by Age Group")
plt.xlabel("Age Group")
plt.ylabel("SIP Amount (₹)")
plt.show()

# -----------------------------
# 3. Gender split pie chart
gender_counts = df["Gender"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(gender_counts, labels=gender_counts.index, autopct="%1.1f%%", startangle=90, colors=sns.color_palette("pastel"))
plt.title("Investor Gender Split")
plt.show()
S