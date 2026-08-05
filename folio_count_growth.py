import matplotlib.pyplot as plt
import pandas as pd

# Data: folio count growth (in Crores)
data = {
    "Date": ["Jan 2022", "Dec 2022", "Dec 2023", "Dec 2024", "Dec 2025"],
    "FolioCount": [13.26, 16.50, 20.75, 23.40, 26.12]  # example milestones
}

df = pd.DataFrame(data)

# Plot line chart
plt.figure(figsize=(10,6))
plt.plot(df["Date"], df["FolioCount"], marker="o", linestyle="-", color="teal")

# Annotate milestones
for i, (date, count) in enumerate(zip(df["Date"], df["FolioCount"])):
    plt.text(date, count+0.3, f"{count} Cr", ha="center", fontsize=9, color="darkblue")

plt.title("Folio Count Growth (Jan 2022 – Dec 2025)")
plt.xlabel("Time")
plt.ylabel("Folio Count (Cr)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
