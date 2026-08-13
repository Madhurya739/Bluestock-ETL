import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Example dataset: fund categories vs months
# Replace with your actual inflow data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"] * 3,
    "Category": (["Equity"] * 12) + (["Debt"] * 12) + (["Hybrid"] * 12),
    "NetInflow": [
        1200, 1500, 1800, 2000, 1700, 1600, 1900, 2100, 2200, 2500, 2400, 2600,  # Equity
        800, 900, 950, 1000, 1100, 1050, 1200, 1300, 1250, 1400, 1350, 1500,     # Debt
        400, 450, 500, 550, 600, 650, 700, 750, 800, 850, 900, 950               # Hybrid
    ]
}

df = pd.DataFrame(data)

# Pivot the data: categories as rows, months as columns
pivot_df = df.pivot(index="Category", columns="Month", values="NetInflow")

# Plot heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(pivot_df, annot=True, fmt="d", cmap="YlGnBu", cbar_kws={'label': 'Net Inflow (₹ Cr)'})

plt.title("Fund Category Net Inflows by Month")
plt.xlabel("Month")
plt.ylabel("Fund Category")
plt.show()S