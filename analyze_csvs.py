import pandas as pd

csv_files = [
    "hdfc_nav_data.csv", "sbi_bluechip_nav_data.csv", "axis_bluechip_nav_data.csv", "icici_bluechip_nav_data.csv", "kotak_bluechip_nav_data.csv",
    "nippon_large_cap_nav_data.csv"
]

for file in csv_files:
    try:
        df = pd.read_csv(file)
        print(f"\n=== {file} ===")
        print("Shape:", df.shape)
        print("Data Types:\n", df.dtypes)
        print("Head:\n", df.head())
    except Exception as e:
        print(f"Error loading {file}: {e}")
