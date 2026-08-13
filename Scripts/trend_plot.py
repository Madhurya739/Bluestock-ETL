import plotly.graph_objects as go
import pandas as pd

# Example monthly SIP inflow data (Jan 2022 – Dec 2025)
# Replace with actual values if you have them
dates = pd.date_range(start="2022-01-01", end="2025-12-01", freq="MS")
sip_inflows = [18000, 18500, 19000, 20000, 21000, 22000, 22500, 23000, 24000, 25000, 26000, 27000,  # 2022
               28000, 28500, 29000, 29500, 30000, 30500, 31000, 31500, 32000, 32500, 33000, 33500,  # 2023
               34000, 34500, 35000, 35500, 36000, 36500, 37000, 37500, 38000, 38500, 39000, 39500,  # 2024
               40000, 40500, 41000, 41500, 42000, 42500, 43000, 43500, 44000, 44500, 45000, 31002]  # 2025 (Dec peak)

# Create figure
fig = go.Figure()

# Add SIP inflow line
fig.add_trace(go.Scatter(
    x=dates,
    y=sip_inflows,
    mode="lines+markers",
    name="SIP Inflows (₹ Cr)",
    line=dict(color="royalblue", width=2)
))

# Annotate Dec 2025 all-time high
fig.add_annotation(
    x="2025-12-01",
    y=31002,
    text="₹31,002 Cr (All-time high)",
    showarrow=True,
    arrowhead=2,
    ax=0,
    ay=-40,
    bgcolor="lightyellow",
    bordercolor="black"
)

# Layout settings
fig.update_layout(
    title="Monthly SIP Inflows (Jan 2022 – Dec 2025)",
    xaxis_title="Month",
    yaxis_title="SIP Inflows (₹ Cr)",
    template="plotly_white"
)

fig.show()
