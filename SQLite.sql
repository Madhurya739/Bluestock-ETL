-- NAV History
CREATE TABLE fact_nav (
    amfi_code TEXT NOT NULL,
    date DATE NOT NULL,
    nav REAL CHECK(nav > 0)
);

-- Investor Transactions
CREATE TABLE fact_transactions (
    investor_id TEXT,
    amfi_code TEXT NOT NULL,
    date DATE NOT NULL,
    transaction_type TEXT CHECK(transaction_type IN ('SIP','Lumpsum','Redemption')),
    amount REAL CHECK(amount > 0),
    kyc_status TEXT CHECK(kyc_status IN ('Verified','Pending','Rejected'))
);

-- Scheme Performance
CREATE TABLE fact_performance (
    amfi_code TEXT NOT NULL,
    date DATE NOT NULL,
    return_1yr REAL,
    return_3yr REAL,
    return_5yr REAL,
    expense_ratio REAL CHECK(expense_ratio BETWEEN 0.1 AND 2.5)
);

-- Assets Under Management
CREATE TABLE fact_aum (
    amfi_code TEXT NOT NULL,
    date DATE NOT NULL,
    aum_value REAL CHECK(aum_value > 0)
);

CREATE TABLE dim_date (
    date_id INTEGER PRIMARY KEY,
    date_value DATE NOT NULL UNIQUE,
    year INTEGER,
    quarter INTEGER,
    month INTEGER,
    day INTEGER,
    weekday TEXT
);

-- Dimension tables
CREATE TABLE dim_fund (
    fund_id INTEGER PRIMARY KEY,
    amfi_code TEXT UNIQUE NOT NULL,
    fund_name TEXT NOT NULL,
    category TEXT,
    manager TEXT
);

SELECT COUNT(*) FROM fact_nav;
SELECT COUNT(*) FROM fact_transactions;
SELECT COUNT(*) FROM fact_performance;
SELECT COUNT(*) FROM fact_aum;

SELECT amfi_code, AVG(nav) AS avg_nav
FROM fact_nav
GROUP BY amfi_code;

SELECT transaction_type, SUM(amount) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

SELECT amfi_code, MAX(return_3yr) AS best_3yr
FROM fact_performance
GROUP BY amfi_code
ORDER BY best_3yr DESC;

SELECT amfi_code, MAX(aum_value) AS latest_aum
FROM fact_aum
GROUP BY amfi_code
ORDER BY latest_aum DESC
LIMIT 5;

SELECT amfi_code,
       strftime('%Y-%m', date) AS month,
       AVG(nav) AS avg_nav
FROM fact_nav
GROUP BY amfi_code, month
ORDER BY amfi_code, month;

SELECT strftime('%Y', date) AS year,
       SUM(amount) AS sip_amount
FROM fact_transactions
WHERE transaction_type = 'SIP'
GROUP BY year
ORDER BY year;

SELECT state, COUNT(*) AS txn_count, SUM(amount) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;
ALTER TABLE fact_transactions ADD COLUMN state TEXT;

SELECT amfi_code, AVG(expense_ratio) AS avg_expense_ratio
FROM fact_performance
GROUP BY amfi_code
HAVING avg_expense_ratio < 1.0
ORDER BY avg_expense_ratio ASC;

SELECT amfi_code, MAX(return_3yr) AS best_3yr
FROM fact_performance
GROUP BY amfi_code
ORDER BY best_3yr DESC
LIMIT 5;

SELECT strftime('%Y', date) AS year,
       SUM(amount) AS redemption_amount
FROM fact_transactions
WHERE transaction_type = 'Redemption'
GROUP BY year
ORDER BY year;


SELECT amfi_code,
       strftime('%Y-Q%q', date) AS quarter,
       AVG(aum_value) AS avg_aum
FROM fact_aum
GROUP BY amfi_code, quarter
ORDER BY amfi_code, quarter;


SELECT amfi_code,
       COUNT(transaction_id) AS txn_count,
       SUM(amount) AS total_invested
FROM fact_transactions
GROUP BY amfi_code
ORDER BY total_invested DESC;

ALTER TABLE fact_transactions ADD COLUMN transaction_id INTEGER PRIMARY KEY AUTOINCREMENT;

CREATE TABLE fact_transactions_new (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    investor_id TEXT,
    amfi_code TEXT NOT NULL,
    date DATE NOT NULL,
    transaction_type TEXT CHECK(transaction_type IN ('SIP','Lumpsum','Redemption')),
    amount REAL CHECK(amount > 0),
    kyc_status TEXT CHECK(kyc_status IN ('Verified','Pending','Rejected'))
);

INSERT INTO fact_transactions_new (investor_id, amfi_code, date, transaction_type, amount, kyc_status)
SELECT investor_id, amfi_code, date, transaction_type, amount, kyc_status
FROM fact_transactions;

DROP TABLE fact_transactions;
ALTER TABLE fact_transactions_new RENAME TO fact_transactions;


SELECT amfi_code,
       COUNT(ROWID) AS txn_count,
       SUM(amount) AS total_invested
FROM fact_transactions
GROUP BY amfi_code
ORDER BY total_invested DESC;

SELECT amfi_code,
       AVG(nav) AS avg_nav,
       (AVG(nav*nav) - AVG(nav)*AVG(nav)) AS variance,
       sqrt(AVG(nav*nav) - AVG(nav)*AVG(nav)) AS std_dev_nav
FROM fact_nav
GROUP BY amfi_code
ORDER BY std_dev_nav DESC;

