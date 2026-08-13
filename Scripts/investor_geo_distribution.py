import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Example dataset
data = {
    "State": ["Telangana","Telangana","Karnataka","Karnataka","Maharashtra","Maharashtra","Delhi","Delhi","Tamil Nadu","Tamil Nadu"]*5,
    "SIPAmount": [2000,2500,3000,3200,4000,4200,5000,4800,3500,3700]*5,
    "CityTier": ["T30","T30","T30","B30","T30","B30","T30","T30","B30","B30"]*5
}
df = pd.DataFrame(data)

# Aggregate SIP by state
state_sip = df.groupby("State")["SIPAmount"].sum().sort_values()

# City tier counts
tier_counts = df["CityTier"].value_counts()

# Create subplots
fig, axes = plt.subplots(1, 2, figsize=(14,6))

# Horizontal bar chart
sns.barplot(x=state_sip.values, y=state_sip.index, palette="Set2", ax=axes[0])
axes[0].set_title("Total SIP Amount by State")
axes[0].set_xlabel("Total SIP Amount (₹)")
axes[0].set_ylabel("State")

# Pie chart
axes[1].pie(tier_counts, labels=tier_counts.index, autopct="%1.1f%%", startangle=90, colors=sns.color_palette("pastel"))
axes[1].set_title("Investor Distribution: T30 vs B30 Cities")

plt.tight_layout()
plt.show()