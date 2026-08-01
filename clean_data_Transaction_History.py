import pandas as pd

# Load raw file
tx = pd.read_csv(r"C:\Users\srisa\project_root\08_investor_transactions.csv")

# Standardise transaction_type
tx['transaction_type'] = tx['transaction_type'].str.lower().map({
    'sip': 'SIP',
    'lumpsum': 'Lumpsum',
    'redemption': 'Redemption'
})

# Validate Amount > 0
tx = tx[tx['Amount'] > 0]

# Fix date formats
tx['date'] = pd.to_datetime(tx['date'], errors='coerce')
tx = tx.dropna(subset=['date'])

# Check KYC status
valid_kyc = ['Approved', 'Pending', 'Rejected']
tx['kyc_status'] = tx['kyc_status'].str.title()
tx = tx[tx['kyc_status'].isin(valid_kyc)]

# Save cleaned file
tx.to_csv(r"C:\Users\srisa\project_root\investor_transactions.csv", index=False)
