# ⚠️ IMPORTANT: Upload Instructions

## Supported Dataset Types

### ✅ Currently Supported: **SALES DATA ONLY**

The ETL pipeline is currently configured to process **sales transaction data** only.

### 📋 Required Columns for Sales Data

Your CSV file **must** contain these columns:
- `order_id` - Unique order identifier
- `order_date` - Date of the order (YYYY-MM-DD format)
- `product_name` - Name of the product
- `category` - Product category
- `quantity` - Quantity sold
- `price` - Unit price

### ✅ Recommended Dataset to Upload

**Use this file:** `sample_dataset_sales_2024.csv`

Location: `/data/raw/sample_dataset_sales_2024.csv`

This file contains 50 sales records and will work perfectly with the ETL pipeline!

---

## ❌ Files That Won't Work (Yet)

These datasets have different column structures and are **not compatible** with the current ETL pipeline:

- ❌ `sample_dataset_employees_2024.csv` - Employee/HR data
- ❌ `sample_dataset_inventory_2024.csv` - Inventory/product data
- ❌ `sample_dataset_finance_2024.csv` - Financial transactions

---

## 🔧 How to Fix the 500 Error

If you see: **"Failed to load resource: the server responded with a status of 500"**

**Cause:** You uploaded a non-sales dataset (like inventory, employees, or finance data)

**Solution:** Upload a sales dataset instead:
1. Go to **Upload Data** page
2. Select `sample_dataset_sales_2024.csv` from `/data/raw/` folder
3. Upload and the ETL will process successfully

---

## 📊 Dashboard Requirements

The dashboard displays:
- **Total Revenue** - calculated from sales data
- **Total Orders** - count of order_id
- **Total Products** - count of unique product_name
- **Top Products** - aggregated by product sales
- **Daily Sales Trend** - aggregated by order_date
- **Category Breakdown** - aggregated by category

All these metrics require **sales transaction data** with the proper column structure.

---

## 🚀 Future Enhancements

To support multiple dataset types (employees, inventory, finance), the system would need:
1. Multiple ETL pipelines (one for each data type)
2. Different database schemas for each dataset
3. Separate dashboard views for each data type
4. Dataset type detection/selection during upload

**Current Version:** Sales data only ✅
