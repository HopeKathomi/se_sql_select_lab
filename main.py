
# STEP 1A: Import libraries
import sqlite3
import pandas as pd

# STEP 1B: Connect to database
conn = sqlite3.connect("data.sqlite")


# Reference: Get all employee records
employee_data = pd.read_sql("""
    SELECT * FROM employees
""", conn)


# STEP 2: Employee number and last name
df_first_five = pd.read_sql("""
    SELECT employeeNumber, lastName
    FROM employees
""", conn)


# STEP 3: Last name followed by employee number
df_five_reverse = pd.read_sql("""
    SELECT lastName, employeeNumber
    FROM employees
""", conn)


# STEP 4: Rename employeeNumber to ID
df_alias = pd.read_sql("""
    SELECT lastName, employeeNumber AS ID
    FROM employees
""", conn)


# STEP 5: Classify employees using CASE
df_executive = pd.read_sql("""
    SELECT
        CASE
            WHEN jobTitle IN ('President', 'VP Sales', 'VP Marketing')
            THEN 'Executive'
            ELSE 'Not Executive'
        END AS role
    FROM employees
""", conn)


# STEP 6: Get the length of each last name
df_name_length = pd.read_sql("""
    SELECT LENGTH(lastName) AS name_length
    FROM employees
""", conn)


# STEP 7: Get the first two letters of each job title
df_short_title = pd.read_sql("""
    SELECT SUBSTR(jobTitle, 1, 2) AS short_title
    FROM employees
""", conn)


# Reference: Get all order details
order_details = pd.read_sql("""
    SELECT * FROM orderDetails
""", conn)


# STEP 8: Calculate total price
sum_total_price = pd.read_sql("""
    SELECT SUM(ROUND(priceEach * quantityOrdered)) AS total_price
    FROM orderDetails
""", conn)

sum_total_price = sum_total_price["total_price"].iloc[0]


# STEP 9: Extract day, month and year
df_day_month_year = pd.read_sql("""
    SELECT
        orderDate,
        STRFTIME('%d', orderDate) AS day,
        STRFTIME('%m', orderDate) AS month,
        STRFTIME('%Y', orderDate) AS year
    FROM orders
""", conn)


# Do not close conn here.
# The pytest tests need access to it.

