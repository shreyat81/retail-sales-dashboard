# Retail Sales Dashboard with Automated ETL Pipeline

A full-stack data engineering project featuring automated ETL pipeline, REST API backend, and interactive data visualization dashboard.

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   CSV File  │ ───> │  ETL Pipeline │ ───> │  SQLite DB  │
└─────────────┘      └──────────────┘      └─────────────┘
                            │                      │
                            ↓                      ↓
                     ┌──────────────┐      ┌─────────────┐
                     │  Flask API   │ <─── │   Backend   │
                     └──────────────┘      └─────────────┘
                            │
                            ↓
                     ┌──────────────┐
                     │  React UI    │
                     │  (Chart.js)  │
                     └──────────────┘
```

## 📋 Features

### Backend (Flask)
- **RESTful API** with 10 endpoints
- **File Upload** with CSV validation (16MB limit)
- **ETL Trigger** on-demand pipeline execution
- **Dashboard Data** aggregated metrics and visualizations
- **SQLite Database** with 5 tables and 6 indexes
- **CORS Enabled** for frontend integration

### ETL Pipeline
- **Extract**: CSV file reading with pandas, metadata collection
- **Transform**: 10-step data cleaning process
  - Remove duplicates
  - Handle missing values
  - Validate dates, prices, quantities
  - Calculate totals
  - Create aggregations (daily sales, product sales)
- **Load**: Database insertion, timestamped CSV exports, ETL logging

### Frontend (React)
- **File Upload Interface** with drag-and-drop support
- **ETL Trigger Button** with progress tracking
- **Interactive Dashboard** with Chart.js visualizations:
  - Line Chart: Daily sales trend (30 days)
  - Bar Chart: Top 10 products by revenue
  - Doughnut Chart: Category breakdown
- **Summary Cards**: Total revenue, orders, products, top category

## 🗄️ Database Schema

### Tables
1. **raw_sales**: Original uploaded data
2. **clean_sales**: Cleaned and validated data
3. **daily_sales**: Daily aggregated metrics
4. **product_sales**: Product-level aggregations
5. **etl_logs**: Pipeline execution tracking

## 🚀 Quick Start

### Prerequisites
- Python 3.9.6+
- Node.js 16+ and npm
- SQLite3

### 1. Clone and Setup

```bash
git clone <repository-url>
cd retail-sales-dashboard
```

### 2. Backend Setup

```bash
# Install Python dependencies
pip install -r backend/requirements.txt

# Initialize database
python backend/database/init_db.py

# Start Flask server (runs on port 5001)
python backend/src/app.py
```

Backend will be available at: `http://localhost:5001`

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server (runs on port 3000)
npm start
```

Frontend will be available at: `http://localhost:3000`

## 📊 Sample Data

A sample CSV file is provided at `data/raw/sample_sales.csv` with 40 sales records.

**Required CSV Columns:**
- `order_id`: Unique order identifier
- `order_date`: Date in YYYY-MM-DD format
- `product_name`: Name of the product
- `category`: Product category
- `quantity`: Quantity sold (integer)
- `price`: Unit price (float)
- `customer_name`: Customer name

## 🔌 API Endpoints

### Health & Upload
- `GET /api/health` - API health check
- `POST /api/upload` - Upload CSV file

### ETL Operations
- `POST /api/etl/trigger` - Trigger ETL pipeline
- `GET /api/etl/logs` - Get ETL execution logs

### Dashboard Data
- `GET /api/dashboard/summary` - Overall metrics
- `GET /api/dashboard/daily-sales` - Daily sales trend
- `GET /api/dashboard/top-products` - Top products by revenue
- `GET /api/dashboard/category-breakdown` - Sales by category

### Sales Data
- `GET /api/sales/recent` - Recent sales records

## 🧪 Usage Workflow

### Via Frontend (Recommended)
1. Open browser to `http://localhost:3000`
2. Click "Upload CSV" tab
3. Select or drag-drop your CSV file
4. Click "Upload File" button
5. Click "Run ETL Pipeline" button
6. Switch to "Dashboard" tab to view visualizations

### Via API (cURL)
```bash
# 1. Upload CSV file
curl -X POST http://localhost:5001/api/upload \
  -F "file=@data/raw/sample_sales.csv"

# 2. Trigger ETL pipeline
curl -X POST http://localhost:5001/api/etl/trigger \
  -H "Content-Type: application/json" \
  -d '{"filename": "sample_sales.csv"}'

# 3. Get dashboard summary
curl http://localhost:5001/api/dashboard/summary
```

## 📁 Project Structure

```
retail-sales-dashboard/
├── backend/                    # Flask API backend
│   ├── database/               # Database scripts
│   │   ├── schema.sql          # Database schema
│   │   ├── init_db.py          # Database initialization
│   │   ├── db_config.py        # Database connection manager
│   │   └── reset_db.py         # Database reset utility
│   ├── src/
│   │   ├── app.py              # Flask application (10 endpoints)
│   │   └── config.py           # Configuration classes
│   └── requirements.txt        # Python dependencies
├── etl/                        # ETL Pipeline
│   ├── pipeline.py             # Main ETL orchestrator
│   ├── extract/
│   │   └── extract.py          # Data extraction (CSV reading)
│   ├── transform/
│   │   └── transform.py        # Data cleaning & transformation
│   └── load/
│       └── load.py             # Data loading (DB & CSV)
├── frontend/                   # React dashboard
│   ├── public/
│   │   └── index.html          # HTML template
│   ├── src/
│   │   ├── App.js              # Main component (tab navigation)
│   │   ├── components/
│   │   │   ├── Dashboard.js    # Charts and visualizations
│   │   │   └── FileUpload.js   # File upload interface
│   │   └── services/
│   │       └── api.js          # API client (axios)
│   └── package.json            # Node dependencies
├── data/
│   ├── raw/                    # Uploaded CSV files
│   │   └── sample_sales.csv    # Sample data (40 records)
│   └── processed/              # Cleaned CSV exports
└── README.md                   # This file
```

## 🛠️ Technologies

### Backend
- **Python 3.9.6** - Core language
- **Flask 3.0.0** - Web framework
- **pandas 2.1.4** - Data processing
- **numpy 1.26.2** - Numerical operations
- **SQLite** - Database

### Frontend
- **React 18.2.0** - UI framework
- **Chart.js 4.4.0** - Data visualization
- **react-chartjs-2 5.2.0** - React Chart.js wrapper
- **axios 1.4.0** - HTTP client

## 📈 Dashboard Metrics

### Summary Cards
- **Total Revenue**: Sum of all sales
- **Total Orders**: Count of transactions
- **Unique Products**: Distinct products sold
- **Top Category**: Best-performing category

### Visualizations
- **Daily Sales Trend** (Line Chart): Revenue over time
- **Top Products** (Bar Chart): Products ranked by revenue
- **Category Breakdown** (Doughnut Chart): Sales distribution by category

## �� Troubleshooting

### Port Already in Use
If port 5001 is occupied, update `backend/src/config.py`:
```python
PORT = 5002  # Change to available port
```

### Database Reset
To clear all data and reinitialize:
```bash
python backend/database/reset_db.py
```

## 📝 Development Notes

### Data Validation
- CSV files must contain all required columns
- Dates must be in YYYY-MM-DD format
- Prices and quantities must be numeric and positive
- Maximum file size: 16MB

### Security Considerations
- CORS is enabled for development (restrict in production)
- File uploads validated by extension and size
- No authentication implemented (add for production)

## 📄 License

MIT License - Feel free to use this project for learning and development.

## �� Author

Shreya Tiwari - Data Engineering Project

---

**Last Updated**: November 2024
