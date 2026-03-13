# Sample Datasets for InsightFlow Dashboard

This folder contains sample CSV files that you can use to test the InsightFlow Analytics Dashboard. Each dataset represents different business scenarios and data types.

## 📊 Available Datasets

### 1. **sample_dataset_sales_2024.csv** ⭐ FEATURED
**Description:** Retail sales transactions for Q1 2024  
**Records:** 50 orders  
**Use Case:** Product sales analysis, revenue tracking, customer insights  

**Columns:**
- `order_id` - Unique order identifier
- `order_date` - Date of purchase
- `product_name` - Name of the product sold
- `category` - Product category (Electronics, Furniture, Office Supplies)
- `quantity` - Number of units sold
- `price` - Unit price
- `customer_name` - Customer name

**Sample Insights:** Total revenue, top products, category performance, daily trends

---

### 2. **sample_dataset_employees_2024.csv**
**Description:** Employee directory and HR data  
**Records:** 30 employees  
**Use Case:** HR analytics, department analysis, salary insights  

**Columns:** employee_id, first_name, last_name, email, department, position, salary, hire_date, status

---

### 3. **sample_dataset_inventory_2024.csv**
**Description:** Product inventory and supplier information  
**Records:** 30 products  
**Use Case:** Inventory management, supplier analysis, stock tracking  

**Columns:** product_id, product_name, category, sku, price, cost, stock_quantity, supplier, last_restocked

---

### 4. **sample_dataset_finance_2024.csv**
**Description:** Financial transactions (income and expenses)  
**Records:** 40 transactions  
**Use Case:** Financial analysis, cash flow tracking, budget management  

**Columns:** transaction_id, transaction_date, account_category, description, amount, type, department, payment_method

---

## 🚀 How to Use

1. Navigate to **"Upload Data"** in the sidebar
2. Drag and drop or click to select a CSV file
3. Files automatically process through the ETL pipeline
4. View analytics on the **Dashboard** tab
5. Manage files in the **Files** section

## 📝 Data Format Requirements

- **Format:** CSV (.csv) with UTF-8 encoding
- **Headers:** First row must contain column names
- **Date Format:** YYYY-MM-DD (e.g., 2024-01-15)
- **Numbers:** Use decimal point (.) not comma

## 💡 Quick Start

**Recommended:** Start with `sample_dataset_sales_2024.csv` for the best dashboard experience!

---

## Legacy Sample Files

- `sample_sales.csv` - 40 sales records (older format)
- `sample_employees.csv` - 30 employee records
- `sample_products.csv` - 30 product records
- `sample_sales.json` - JSON format example
