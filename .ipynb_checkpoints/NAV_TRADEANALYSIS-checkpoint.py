import pandas as pd
import plotly.express as px

# Example: load NAV dataset (replace with your actual file)
# nav_df should have columns: Date, Scheme, NAV
nav_df = pd.read_csv("nav_data.csv", parse_dates=["Date"])

# Line chart of NAV trends
fig = px.line(nav_df, x="Date", y="NAV", color="Scheme",
              title="Daily NAV Trend (2022–2026)",
              labels={"NAV":"Net Asset Value", "Date":"Date"})

# Highlight 2023 bull run
fig.add_vrect(x0="2023-01-01", x1="2023-12-31",
              fillcolor="green", opacity=0.2,
              annotation_text="2023 Bull Run", annotation_position="top left")

# Highlight 2024 market corrections
fig.add_vrect(x0="2024-01-01", x1="2024-12-31",
              fillcolor="red", opacity=0.2,
              annotation_text="2024 Corrections", annotation_position="top left")

# Show interactive chart
fig.show()
