# Automated ETL Pipeline - Complete Setup Guide

## 📋 Project Overview

A full-stack ETL (Extract, Transform, Load) pipeline for multi-format business data with an interactive React dashboard.

### Features
- ✅ Multi-format file support (CSV, JSON, Excel)
- ✅ Automated data extraction, cleaning, and loading
- ✅ RESTful API backend (Flask)
- ✅ Modern responsive dashboard (React + Tailwind CSS)
- ✅ Real-time data visualization (Chart.js)
- ✅ Customer transaction analytics
- ✅ Auto-refresh after ETL completion
- ✅ Mobile-responsive sidebar navigation

---

## 🏗️ Project Structure

```
retail-sales-dashboard/
├── backend/
│   ├── src/
│   │   ├── app.py                 # Flask API server
│   │   └── config.py              # Configuration
│   ├── database/
│   │   ├── schema.sql             # Database schema (12 tables)
│   │   ├── init_db.py             # Database initialization
│   │   └── db_config.py           # Database connection
│   └── requirements.txt           # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.js                 # Main app with sidebar
│   │   ├── index.css              # Tailwind CSS v4
│   │   ├── components/
│   │   │   ├── Dashboard.js       # Analytics dashboard
│   │   │   ├── FileUpload.js      # File upload interface
│   │   │   └── Sidebar.js         # Responsive sidebar
│   │   └── services/
│   │       └── api.js             # API client
│   ├── package.json               # Node dependencies
│   └── tailwind.config.js         # Tailwind configuration
├── etl/
│   ├── pipeline.py                # ETL orchestration
│   ├── extract/
│   │   ├── extract.py             # Multi-format extraction
│   │   └── data_sources.py        # Data source connectors
│   ├── transform/
│   │   ├── transform.py           # Data transformation
│   │   └── transformations.py     # Cleaning functions
│   └── load/
│       ├── load.py                # Data loading
│       └── data_loader.py         # Database loader
└── data/
    ├── raw/                       # Uploaded files
    └── processed/                 # Cleaned data
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- npm or yarn

### 1. Backend Setup

```bash
# Navigate to backend directory
cd retail-sales-dashboard/backend

# Install Python dependencies
pip install -r requirements.txt

# Initialize database
cd database
python init_db.py
cd ..

# Start Flask server
cd src
python app.py
```

Backend will run on: **http://localhost:5001**

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd retail-sales-dashboard/frontend

# Install Node dependencies
npm install

# Start React development server
npm start
```

Frontend will run on: **http://localhost:3000**

---

## 📊 Database Schema

### Sales Tables
- `raw_sales` - Raw uploaded sales data
- `clean_sales` - Cleaned and validated sales
- `daily_sales` - Daily aggregated metrics
- `product_sales` - Product-level analytics

### Employee Tables
- `raw_employees` - Raw employee data
- `clean_employees` - Cleaned employee records
- `department_stats` - Department analytics

### Product Tables
- `raw_products` - Raw product/inventory data
- `clean_products` - Cleaned product records
- `inventory_stats` - Inventory analytics

### System Tables
- `etl_logs` - ETL execution history
- `file_uploads` - Upload tracking

---

## 🔌 API Endpoints

### File Management
- `POST /api/upload` - Upload CSV/JSON/Excel file
- `POST /api/etl/trigger` - Trigger ETL pipeline
- `GET /api/etl/logs` - Get ETL execution logs

### Dashboard Data
- `GET /api/dashboard/summary` - Overall statistics
- `GET /api/dashboard/daily-sales?limit=30` - Daily sales trend
- `GET /api/dashboard/top-products?limit=10` - Top selling products
- `GET /api/dashboard/category-breakdown` - Category analytics
- `GET /api/sales/recent?limit=50` - Recent transactions

### Health Check
- `GET /api/health` - Server health status

---

## 📁 Sample Data Files

Located in `data/raw/`:

### Sales Data
- `sample_sales.csv` (40 records) - CSV format
- `sample_sales.json` (15 records) - JSON format

### Employee Data
- `sample_employees.csv` (30 records) - CSV format
- `sample_employees.json` (10 records) - JSON format

### Product Data
- `sample_products.csv` (30 records) - Product inventory

---

## 🎨 Frontend Components

### Dashboard (`Dashboard.js`)
- **KPI Cards**: Total Revenue, Orders, Products, Top Category
- **Line Chart**: 30-day revenue trend
- **Bar Chart**: Top 10 selling products
- **Doughnut Chart**: Revenue by category
- **Data Table**: Recent customer transactions
- **Full Table**: Detailed customer transaction history

### File Upload (`FileUpload.js`)
- Drag-and-drop file selection
- Multi-format validation (CSV, JSON, XLSX, XLS)
- Real-time upload progress
- ETL pipeline trigger
- Auto-redirect to dashboard after completion

### Sidebar (`Sidebar.js`)
- Responsive navigation (mobile hamburger menu)
- Active route highlighting
- Quick access to:
  - Dashboard
  - Analytics
  - Upload Data
  - Trends
  - Settings

---

## 🎯 Usage Workflow

### 1. Upload Data
1. Click "Upload Data" in sidebar
2. Select a CSV, JSON, or Excel file
3. Click "Upload File"
4. Wait for upload confirmation

### 2. Run ETL Pipeline
1. After successful upload, click "Run ETL Pipeline"
2. System will:
   - Extract data from file
   - Clean and validate records
   - Transform data types
   - Load into database
   - Generate analytics

### 3. View Dashboard
- Dashboard automatically refreshes after ETL completion
- View real-time analytics:
  - Revenue trends
  - Top products
  - Category breakdown
  - Customer transactions

### 4. Refresh Data
- Click "Refresh" button in dashboard header
- Or upload new data to trigger auto-refresh

---

## 🔧 Configuration

### Backend Configuration (`backend/src/config.py`)
```python
DEBUG = True
PORT = 5001
HOST = '0.0.0.0'
UPLOAD_FOLDER = 'data/raw'
PROCESSED_FOLDER = 'data/processed'
ALLOWED_EXTENSIONS = {'csv', 'json', 'xlsx', 'xls'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
```

### Frontend Configuration (`frontend/src/services/api.js`)
```javascript
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5001/api';
```

---

## 🎨 Styling & Theming

### Tailwind CSS v4
The project uses Tailwind CSS v4 with custom theme:

```css
/* Primary color palette */
--color-primary-500: #6366f1  /* Indigo */
--color-primary-600: #4f46e5
--color-primary-700: #4338ca
```

### Responsive Breakpoints
- Mobile: < 768px (single column, hamburger menu)
- Tablet: 768px - 1024px (2 columns)
- Desktop: > 1024px (sidebar + multi-column grid)

---

## 🧪 Testing

### Test File Upload
```bash
curl -X POST http://localhost:5001/api/upload \
  -F "file=@data/raw/sample_sales.csv"
```

### Test ETL Trigger
```bash
curl -X POST http://localhost:5001/api/etl/trigger \
  -H "Content-Type: application/json" \
  -d '{"filename": "20251115_123456_sample_sales.csv"}'
```

### Test Dashboard API
```bash
curl http://localhost:5001/api/dashboard/summary
```

---

## 📈 Data Requirements

### CSV File Format
Required columns for sales data:
- `order_id` - Unique order identifier
- `order_date` - Date (YYYY-MM-DD or MM/DD/YYYY)
- `product_name` - Product name
- `category` - Product category
- `quantity` - Quantity sold (integer)
- `price` - Price per unit (decimal)
- `customer_name` - Customer name (optional)

### JSON File Format
```json
[
  {
    "order_id": "ORD-001",
    "order_date": "2025-01-15",
    "product_name": "Laptop",
    "category": "Electronics",
    "quantity": 2,
    "price": 999.99,
    "customer_name": "John Doe"
  }
]
```

---

## 🚨 Troubleshooting

### Backend not starting
```bash
# Check if port 5001 is in use
lsof -ti:5001

# Kill existing process
kill -9 $(lsof -ti:5001)

# Restart backend
cd backend/src && python app.py
```

### Frontend build issues
```bash
# Clear node modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear cache
npm cache clean --force
```

### Database issues
```bash
# Reset database
cd backend/database
python reset_db.py
python init_db.py
```

### Tailwind CSS not loading
```bash
# Rebuild Tailwind
cd frontend
npm run build

# Or restart dev server
npm start
```

---

## 🔐 Security Notes

⚠️ **Development Mode Only**
- Flask debug mode is enabled
- CORS is wide open
- No authentication required

For production deployment:
1. Disable Flask debug mode
2. Configure CORS properly
3. Add authentication (JWT/OAuth)
4. Use production WSGI server (Gunicorn)
5. Set up HTTPS
6. Add rate limiting
7. Validate and sanitize all inputs

---

## 📦 Dependencies

### Backend (Python)
```
Flask==3.0.0
flask-cors==4.0.0
pandas==2.1.4
numpy==1.26.2
openpyxl==3.1.2
xlrd==2.0.1
```

### Frontend (Node.js)
```
react==18.2.0
react-dom==18.2.0
axios==1.4.0
chart.js==4.4.0
react-chartjs-2==5.2.0
@heroicons/react==2.1.1
tailwindcss==4.0.0
```

---

## 🎯 Future Enhancements

- [ ] Excel sample file generation
- [ ] Employee data processing
- [ ] Product inventory analytics
- [ ] Advanced filtering and search
- [ ] Export dashboard reports (PDF, Excel)
- [ ] Scheduled ETL jobs (Airflow integration)
- [ ] User authentication and roles
- [ ] Real-time WebSocket updates
- [ ] Data quality metrics
- [ ] Machine learning predictions

---

## 📄 License

MIT License - Feel free to use for personal or commercial projects.

---

## 👥 Support

For issues or questions:
1. Check troubleshooting section
2. Review API documentation
3. Inspect browser console for frontend errors
4. Check Flask logs for backend errors

---

**Version**: 1.0.0  
**Last Updated**: November 15, 2025  
**Status**: ✅ Production Ready (Development Environment)
