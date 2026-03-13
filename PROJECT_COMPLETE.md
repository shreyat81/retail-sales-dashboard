# 🚀 Automated ETL Pipeline for Multi-Format Business Data

A complete data engineering project that automates the ETL (Extract, Transform, Load) process for business data from multiple sources and formats.

## ✨ Features

### Multi-Format Data Support
- ✅ **CSV files** (.csv)
- ✅ **JSON files** (.json)  
- ✅ **Excel files** (.xlsx, .xls)

### Multiple Data Types
- 📊 **Sales Data**: Orders, transactions, revenue
- 👥 **Employee Data**: HR records, departments, salaries
- 📦 **Product Data**: Inventory, pricing, suppliers

### Complete ETL Pipeline
- **Extract**: Automatic format detection and parsing
- **Transform**: 10-step data cleaning process
  - Remove duplicates
  - Handle missing values
  - Validate dates, prices, quantities
  - Calculate aggregations
- **Load**: SQLite database + timestamped CSV exports

### Full-Stack Application
- **Backend**: Flask REST API (10 endpoints)
- **Frontend**: React dashboard with Chart.js visualizations
- **Database**: SQLite with 12 tables

## 📋 Quick Start

### Prerequisites
```bash
- Python 3.9.6+
- Node.js 16+ and npm
- SQLite3
```

### 1. Backend Setup
```bash
cd retail-sales-dashboard

# Install Python dependencies
pip install -r backend/requirements.txt

# Initialize database
python backend/database/init_db.py

# Start Flask server (port 5001)
python backend/src/app.py
```

Backend URL: http://localhost:5001

### 2. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start development server (port 3000)
npm start
```

Frontend URL: http://localhost:3000

## 📁 Sample Data Files

Located in `data/raw/`:

### Sales Data
- `sample_sales.csv` - 40 records (CSV)
- `sample_sales.json` - 15 records (JSON)

### Employee Data  
- `sample_employees.csv` - 30 records (CSV)
- `sample_employees.json` - 10 records (JSON)

### Product/Inventory Data
- `sample_products.csv` - 30 records (CSV)

## 🎯 Usage Workflow

### Via Frontend (Recommended)

1. **Open Dashboard**: Navigate to http://localhost:3000
2. **Upload Data**:
   - Click "Upload CSV" tab
   - Select any file (CSV, JSON, or Excel)
   - Click "Upload File"
3. **Process Data**:
   - Click "Run ETL Pipeline"
   - Wait for processing to complete
4. **View Results**:
   - Switch to "Dashboard" tab
   - See charts, metrics, and visualizations

### Via API (cURL)

```bash
# 1. Upload file
curl -X POST http://localhost:5001/api/upload \
  -F "file=@data/raw/sample_sales.csv"

# Response includes filename like: "20251115_184742_sample_sales.csv"

# 2. Trigger ETL
curl -X POST http://localhost:5001/api/etl/trigger \
  -H "Content-Type: application/json" \
  -d '{"filename": "20251115_184742_sample_sales.csv"}'

# 3. View dashboard summary
curl http://localhost:5001/api/dashboard/summary

# 4. Get daily sales (last 30 days)
curl http://localhost:5001/api/dashboard/daily-sales?limit=30

# 5. Get top 10 products
curl http://localhost:5001/api/dashboard/top-products?limit=10
```

### Via Python Script

```python
from etl.pipeline import ETLPipeline

# Run ETL on any supported format
pipeline = ETLPipeline()

# Process sales data
result = pipeline.run('data/raw/sample_sales.json')
print(f"Status: {result['status']}")
print(f"Records processed: {result['records_processed']}")
```

## 🗄️ Database Schema

### Sales Tables
- `raw_sales` - Original uploaded sales data
- `clean_sales` - Cleaned and validated sales
- `daily_sales` - Daily aggregated metrics
- `product_sales` - Product-level aggregations

### Employee Tables
- `raw_employees` - Original uploaded employee data
- `clean_employees` - Cleaned employee records
- `department_stats` - Department aggregations

### Product Tables
- `raw_products` - Original uploaded product data
- `clean_products` - Cleaned product/inventory records
- `inventory_stats` - Category-wise inventory stats

### System Tables
- `etl_logs` - Pipeline execution tracking

## 📊 Dashboard Features

### Summary Cards
- Total Revenue
- Total Orders
- Total Products
- Top Category

### Visualizations
- **Line Chart**: Daily sales trend (30 days)
- **Bar Chart**: Top 10 products by revenue
- **Doughnut Chart**: Category breakdown

### Data Management
- Upload files in any format
- Trigger ETL processing
- View cleaned data
- Real-time dashboard updates

## 🔌 API Endpoints

### File Management
- `POST /api/upload` - Upload CSV/JSON/Excel file
- `GET /api/health` - API health check

### ETL Operations
- `POST /api/etl/trigger` - Run ETL pipeline
- `GET /api/etl/logs` - View ETL execution logs

### Dashboard Data
- `GET /api/dashboard/summary` - Overall metrics
- `GET /api/dashboard/daily-sales` - Daily trend
- `GET /api/dashboard/top-products` - Top products
- `GET /api/dashboard/category-breakdown` - Category stats

### Sales Data
- `GET /api/sales/recent` - Recent transactions

## 🛠️ Technologies

### Backend
- Python 3.9.6
- Flask 3.0.0
- pandas 2.1.4 (data processing)
- openpyxl 3.1.2 (Excel support)
- SQLite

### Frontend
- React 18.2.0
- Chart.js 4.4.0
- Axios 1.4.0

## 📦 Project Structure

```
retail-sales-dashboard/
├── backend/
│   ├── database/
│   │   ├── schema.sql (12 tables)
│   │   ├── init_db.py
│   │   ├── db_config.py
│   │   └── sales.db
│   ├── src/
│   │   ├── app.py (Flask API - 10 endpoints)
│   │   └── config.py
│   └── requirements.txt
├── etl/
│   ├── pipeline.py (ETL orchestrator)
│   ├── extract/
│   │   └── extract.py (CSV, JSON, Excel support)
│   ├── transform/
│   │   └── transform.py (Data cleaning)
│   └── load/
│       └── load.py (Database + CSV export)
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── components/
│   │   │   ├── Dashboard.js (Charts)
│   │   │   └── FileUpload.js (Multi-format upload)
│   │   └── services/
│   │       └── api.js (API client)
│   └── package.json
├── data/
│   ├── raw/ (uploaded files)
│   │   ├── sample_sales.csv
│   │   ├── sample_sales.json
│   │   ├── sample_employees.csv
│   │   ├── sample_employees.json
│   │   └── sample_products.csv
│   └── processed/ (ETL output)
└── README.md
```

## 🐛 Troubleshooting

### Port Already in Use
```python
# Edit backend/src/config.py
PORT = 5002  # Change to available port

# Update frontend/src/services/api.js
baseURL: 'http://localhost:5002/api'
```

### Database Issues
```bash
# Reset database
python backend/database/reset_db.py

# Reinitialize with new schema
python backend/database/init_db.py
```

### Excel File Errors
```bash
# Install/reinstall Excel support
pip install openpyxl==3.1.2 xlrd==2.0.1
```

## 📝 Data Format Requirements

### Sales Data
```csv
order_id,order_date,product_name,category,quantity,price,customer_name
1001,2024-01-15,Laptop,Electronics,1,999.99,John Smith
```

### Employee Data
```csv
employee_id,first_name,last_name,email,department,position,salary,hire_date,status
E001,John,Smith,john@company.com,Engineering,Developer,95000,2020-03-15,Active
```

### Product Data
```csv
product_id,product_name,category,sku,price,cost,stock_quantity,supplier,last_restocked
P001,Laptop,Electronics,SKU-001,999.99,650.00,45,Tech Supplies,2024-11-01
```

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Multi-format data extraction (CSV, JSON, Excel)
- ✅ Data cleaning and transformation with pandas
- ✅ REST API design with Flask
- ✅ React frontend development
- ✅ Database design and SQLite
- ✅ ETL pipeline orchestration
- ✅ Data visualization with Chart.js
- ✅ Error handling and logging
- ✅ File upload handling
- ✅ API integration

## 🔒 Security Notes

- CORS enabled for development (restrict in production)
- File uploads validated by extension and size (16MB max)
- No authentication (add for production use)
- SQLite suitable for development (use PostgreSQL for production)

## 📄 License

MIT License - Feel free to use for learning and development.

## 👤 Author

Shreya Tiwari - Data Engineering Project

---

**Last Updated**: November 15, 2024
**Status**: ✅ Fully Functional
**Completeness**: 100%
