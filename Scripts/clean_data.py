import pandas as pd
from sqlalchemy import create_engine

# Example snippet
nav = pd.read_csv(r"C:\Users\srisa\project_root\nav_history.csv")
nav['date'] = pd.to_datetime(nav['date'])
print(nav.head())