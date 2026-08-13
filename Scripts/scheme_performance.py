import pandas as pd

def clean_scheme_performance(file_path, output_path="cleaned_scheme_performance.csv"):
    # Load dataset
    df = pd.read_csv(file_path)

    # 1. Validate all return values are numeric
    return_cols = [c for c in df.columns if "return" in c.lower()]
    for col in return_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Flag anomalies: e.g., negative returns beyond -100% or absurdly high > 200%
    anomalies = {}
    for col in return_cols:
        anomalies[col] = df[(df[col] < -100) | (df[col] > 200)].index.tolist()

    # 2. Validate expense_ratio range (0.1% – 2.5%)
    if "expense_ratio" in df.columns:
        df["expense_ratio"] = pd.to_numeric(df["expense_ratio"], errors="coerce")
        invalid_expense = df[
            (df["expense_ratio"] < 0.1) | (df["expense_ratio"] > 2.5)
        ].index.tolist()
    else:
        invalid_expense = []

    # Drop rows with invalid expense_ratio or NaN returns
    df = df.drop(invalid_expense).dropna(subset=return_cols)

    # Save cleaned output
    df.to_csv(output_path, index=False)
    print(f"Success! Cleaned data saved to {output_path}")
    print(f"Anomalies flagged: {anomalies}")
    return df, anomalies
