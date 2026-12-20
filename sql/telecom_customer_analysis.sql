```sql
-- ============================================
-- TELECOM CUSTOMER INTELLIGENCE PROJECT
-- SQL CUSTOMER CHURN ANALYSIS
-- Database: PostgreSQL
-- ============================================


-- ============================================
-- 1. TABLE STRUCTURE ADJUSTMENTS
-- ============================================

ALTER TABLE customers
ALTER COLUMN multiple_lines TYPE VARCHAR(30);

ALTER TABLE customers
ALTER COLUMN phone_service TYPE VARCHAR(30);

ALTER TABLE customers
ALTER COLUMN online_security TYPE VARCHAR(30);

ALTER TABLE customers
ALTER COLUMN tech_support TYPE VARCHAR(30);

ALTER TABLE customers
ALTER COLUMN streaming_tv TYPE VARCHAR(30);


-- ============================================
-- 2. BASIC CUSTOMER QUERIES
-- ============================================

-- Total number of customers
SELECT COUNT(*)
FROM customers;

-- Top 10 customers by monthly charges
SELECT customer_id, monthly_charges
FROM customers
ORDER BY monthly_charges DESC
LIMIT 10;

-- Customers ordered by tenure
SELECT customer_id, tenure_months
FROM customers
ORDER BY tenure_months ASC;

-- Customer churn status, ordered by monthly charges
SELECT customer_id, churn
FROM customers
ORDER BY monthly_charges DESC;

-- Number of customers by contract type
SELECT contract_type, COUNT(*)
FROM customers
GROUP BY contract_type;


-- ============================================
-- 3. AGGREGATE FUNCTIONS
-- ============================================

-- Total customers
SELECT COUNT(*)
FROM customers;

-- Total churned customers
SELECT COUNT(*)
FROM customers
WHERE churn = 'Yes';

-- Total customers who did not churn
SELECT COUNT(*)
FROM customers
WHERE churn = 'No';

-- Average monthly charges of churned customers
SELECT AVG(monthly_charges)
FROM customers
WHERE churn = 'Yes';

-- Average monthly charges of retained customers
SELECT AVG(monthly_charges)
FROM customers
WHERE churn = 'No';


-- ============================================
-- 4. GROUP BY AND HAVING
-- ============================================

-- GROUP BY can compare multiple groups in one query.
-- Customer count by churn status
SELECT
    churn,
    COUNT(*) AS customer_count
FROM customers
GROUP BY churn;

-- Average monthly charges by churn status
SELECT
    churn,
    AVG(monthly_charges) AS average_charges
FROM customers
GROUP BY churn;

-- Customer count by contract type
SELECT
    contract_type,
    COUNT(*)
FROM customers
GROUP BY contract_type;

-- Average monthly charges by contract type
SELECT
    contract_type,
    ROUND(AVG(monthly_charges), 2) AS contract_monthly_charges
FROM customers
GROUP BY contract_type;

-- Churned customers by contract type
SELECT
    contract_type,
    COUNT(*)
FROM customers
WHERE churn = 'Yes'
GROUP BY contract_type;

-- Contract types with more than 1,000 customers
SELECT
    contract_type,
    COUNT(*)
FROM customers
GROUP BY contract_type
HAVING COUNT(*) > 1000;

-- Contract types with average monthly charges above 75
SELECT
    contract_type,
    AVG(monthly_charges)
FROM customers
GROUP BY contract_type
HAVING AVG(monthly_charges) > 75;

-- Internet services with more than 300 churned customers
SELECT
    internet_service,
    COUNT(*)
FROM customers
WHERE churn = 'Yes'
GROUP BY internet_service
HAVING COUNT(*) > 300;


-- ============================================
-- 5. CHURN ANALYSIS
-- ============================================

-- Churn percentage by contract type
SELECT
    contract_type,
    COUNT(*) AS total_customers,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,
    ROUND(
        SUM(
            CASE
                WHEN churn = 'Yes' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS churn_percentage
FROM customers
GROUP BY contract_type
ORDER BY churn_percentage DESC;

-- Average tenure grouped by churn status
-- The SUM column is retained as a practice exercise.
SELECT
    churn,
    AVG(tenure_months) AS average_tenure,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers
FROM customers
GROUP BY churn
ORDER BY average_tenure;


-- ============================================
-- 6. CONTRACT AND INTERNET ANALYSIS
-- ============================================

-- Top five contract and internet service combinations
-- among churned customers
SELECT
    internet_service,
    contract_type,
    COUNT(*) AS customer_count
FROM customers
WHERE churn = 'Yes'
GROUP BY contract_type, internet_service
ORDER BY customer_count
LIMIT 5;

-- Churn percentage by contract type
SELECT
    COUNT(*) AS total_customers,
    contract_type,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) * 100.0 / COUNT(*) AS churn_percentage
FROM customers
GROUP BY contract_type
ORDER BY churn_percentage DESC;

-- Churn percentage by internet service
SELECT
    COUNT(*) AS total_customers,
    internet_service,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) * 100.0 / COUNT(*) AS churn_percentage
FROM customers
GROUP BY internet_service
ORDER BY churn_percentage DESC;

-- Average monthly charges by internet service and churn status
SELECT
    internet_service,
    churn,
    COUNT(*) AS total_customers,
    ROUND(AVG(monthly_charges), 2) AS average_monthly_charges
FROM customers
GROUP BY internet_service, churn
ORDER BY internet_service, churn;

-- Customer count by contract and churn status
-- for Fiber optic customers
SELECT
    contract_type,
    churn,
    COUNT(*) AS total_customers
FROM customers
WHERE internet_service = 'Fiber optic'
GROUP BY contract_type, churn
ORDER BY contract_type, churn;

-- Churn percentage by contract type
-- for Fiber optic customers
SELECT
    contract_type,
    COUNT(*) AS total_customers,
    SUM(
        CASE
            WHEN churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,
    ROUND(
        SUM(
            CASE
                WHEN churn = 'Yes' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS churn_percentage
FROM customers
WHERE internet_service = 'Fiber optic'
GROUP BY contract_type
ORDER BY churn_percentage DESC;

-- Average monthly charges by contract and churn status
-- for Fiber optic customers
SELECT
    contract_type,
    churn,
    COUNT(*) AS total_customers,
    ROUND(AVG(monthly_charges), 2) AS average_monthly_charges
FROM customers
WHERE internet_service = 'Fiber optic'
GROUP BY contract_type, churn
ORDER BY contract_type, churn;

-- Average tenure by contract and churn status
-- for Fiber optic customers
SELECT
    contract_type,
    churn,
    COUNT(*) AS total_customers,
    ROUND(AVG(tenure_months), 2) AS average_tenure
FROM customers
WHERE internet_service = 'Fiber optic'
GROUP BY contract_type, churn
ORDER BY contract_type, churn;
```