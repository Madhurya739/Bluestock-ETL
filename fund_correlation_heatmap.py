import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# Example: Simulated NAV data for 10 funds
# Replace this with your actual NAV dataset (CSV/Excel)
dates = pd.date_range(start="2022-01-01", end="2022-12-31", freq="D")
np.random.seed(42)

nav_data = {
    f"Fund{i+1}": 100 + np.cumsum(np.random.randn(len(dates))) for i in range(10)
}
df_nav = pd.DataFrame(nav_data, index=dates)

# -----------------------------
# 1. Compute daily returns
df_returns = df_nav.pct_change().dropna()

# -----------------------------
# 2. Compute correlation matrix
corr_matrix = df_returns.corr()

# -----------------------------
# 3. Plot Seaborn heatmap
plt.figure(figsize=(10,8))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", center=0, linewidths=0.5)
plt.title("NAV Return Correlation Matrix (10 Funds)")
plt.show()
