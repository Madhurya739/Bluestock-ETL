# Mutual Fund Analytics Data Dictionary

## Table: fact_nav
| Column     | Data Type | Business Definition | Source Reference |
|------------|-----------|---------------------|-----------------|
| amfi_code  | TEXT      | Unique identifier for the mutual fund scheme (AMFI code). | Cleaned NAV history CSV (`cleaned_nav_history.csv`) |
| date       | DATE      | Trading date for NAV value. | NAV history dataset |
| nav        | REAL      | Net Asset Value per unit of the scheme (must be > 0). | NAV history dataset |

---

## Table: fact_transactions
| Column          | Data Type | Business Definition | Source Reference |
|-----------------|-----------|---------------------|-----------------|
| investor_id     | TEXT      | Identifier for the investor (may be anonymized). | Investor transactions CSV (`cleaned_investor_transactions.csv`) |
| amfi_code       | TEXT      | Fund identifier (AMFI code). | Investor transactions dataset |
| date            | DATE      | Transaction date. | Investor transactions dataset |
| transaction_type| TEXT      | Type of transaction: SIP, Lumpsum, Redemption. | Standardized from raw transaction labels |
| amount          | REAL      | Transaction amount (must be > 0). | Investor transactions dataset |
| kyc_status      | TEXT      | Investor KYC verification status: Verified, Pending, Rejected. | Investor transactions dataset |

---

## Table: fact_performance
| Column       | Data Type | Business Definition | Source Reference |
|--------------|-----------|---------------------|-----------------|
| amfi_code    | TEXT      | Fund identifier (AMFI code). | Scheme performance CSV (`cleaned_scheme_performance.csv`) |
| date         | DATE      | Reporting date for performance metrics. | Scheme performance dataset |
| return_1yr   | REAL      | Annualized return over 1 year (%). | Scheme performance dataset |
| return_3yr   | REAL      | Annualized return over 3 years (%). | Scheme performance dataset |
| return_5yr   | REAL      | Annualized return over 5 years (%). | Scheme performance dataset |
| expense_ratio| REAL      | Fund’s expense ratio (%), must be between 0.1 and 2.5. | Scheme performance dataset |

---

## Table: fact_aum
| Column     | Data Type | Business Definition | Source Reference |
|------------|-----------|---------------------|-----------------|
| amfi_code  | TEXT      | Fund identifier (AMFI code). | AUM dataset (`cleaned_aum.csv`) |
| date       | DATE      | Reporting date for AUM snapshot. | AUM dataset |
| aum_value  | REAL      | Assets Under Management value (in crores or millions, depending on source). | AUM dataset |

---

## Notes
- **[amfi_code](ca://s?q=AMFI_code_definition)** is the common key across all fact tables.
- **[date](ca://s?q=Date_column_definition)** is used for time-series analysis and joins.
- All datasets are sourced from **cleaned CSVs** prepared via your Python ETL scripts.
- Constraints (e.g., NAV > 0, valid KYC status, expense ratio range) ensure data quality.

