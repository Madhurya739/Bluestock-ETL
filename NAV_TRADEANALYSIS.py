import pandas as pd
import plotly.express as px

# Load your NAV dataset (replace with actual file path if needed)
# nav_history.csv should have columns: Date, Scheme, NAV
nav_df = pd.read_csv("nav_history.csv", parse_dates=["Date"])

# Create the line chart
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

# Export chart as PNG (requires kaleido)
fig.write_image("nav_trend.png")
