import pandas as pd

fund_master = pd.read_csv("fund_master.csv", on_bad_lines="skip")

print("Unique Fund Houses:", fund_master['fund_house'].unique())
print("Unique Categories:", fund_master['category'].unique())
print("Unique Sub-Categories:", fund_master['sub_category'].unique())
print("Unique Risk Grades:", fund_master['risk_grade'].unique())
