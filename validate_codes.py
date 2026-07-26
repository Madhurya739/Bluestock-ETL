import pandas as pd

fund_master = pd.read_csv("fund_master.csv")
nav_history = pd.read_csv("nav_history.csv")

missing_codes = set(fund_master['scheme_code']) - set(nav_history['scheme_code'])
extra_codes = set(nav_history['scheme_code']) - set(fund_master['scheme_code'])

print("Missing codes (in fund_master but not in nav_history):", missing_codes)
print("Extra codes (in nav_history but not in fund_master):", extra_codes)
