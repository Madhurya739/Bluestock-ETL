import pandas as pd

# Example fund metrics dataset
funds = pd.DataFrame({
    'fund_name': ['SBI Bluechip','HDFC Top 100','ICICI Bluechip','Axis Growth','Kotak Equity'],
    'risk_grade': ['Moderate','High','Moderate','Low','High'],
    'sharpe_ratio': [1.25, 1.40, 1.10, 0.95, 1.35]
})

def recommend_funds(risk_appetite):
    # Filter by risk appetite
    subset = funds[funds['risk_grade'] == risk_appetite]
    
    # Sort by Sharpe ratio
    top3 = subset.sort_values('sharpe_ratio', ascending=False).head(3)
    
    # Print recommendation table
    print(top3[['fund_name','risk_grade','sharpe_ratio']])

# Example usage
recommend_funds("Moderate")

o/P: 
     fund_name risk_grade  sharpe_ratio
0    SBI Bluechip   Moderate          1.25
2  ICICI Bluechip   Moderate          1.10
