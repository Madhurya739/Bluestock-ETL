import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

fig = px.line(nav_df, x="Date", y="NAV", color="Scheme",
              title="Daily NAV Trend (2022–2026)")
fig.show()
