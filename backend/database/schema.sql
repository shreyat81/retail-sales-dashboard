-- Table to store raw sales data as uploaded
CREATE TABLE IF NOT EXISTS raw_sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT,
    order_date TEXT,
    product_name TEXT,
    category TEXT,
    quantity TEXT,
    price TEXT,
    customer_name TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store cleaned sales data
CREATE TABLE IF NOT EXISTS clean_sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT NOT NULL,
    order_date DATE NOT NULL,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    customer_name TEXT,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store aggregated daily sales
CREATE TABLE IF NOT EXISTS daily_sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date DATE NOT NULL,
    total_revenue DECIMAL(10, 2) NOT NULL,
    total_orders INTEGER NOT NULL,
    total_quantity INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(sale_date)
);

-- Table to store product-wise aggregated data
CREATE TABLE IF NOT EXISTS product_sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    total_quantity INTEGER NOT NULL,
    total_revenue DECIMAL(10, 2) NOT NULL,
    order_count INTEGER NOT NULL,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(product_name)
);

-- Table to log ETL pipeline runs
CREATE TABLE IF NOT EXISTS etl_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP,
    status TEXT NOT NULL,
    records_processed INTEGER,
    records_cleaned INTEGER,
    error_message TEXT,
    file_name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ========== EMPLOYEE TABLES ==========

-- Table to store raw employee data as uploaded
CREATE TABLE IF NOT EXISTS raw_employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    department TEXT,
    position TEXT,
    salary TEXT,
    hire_date TEXT,
    status TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store cleaned employee data
CREATE TABLE IF NOT EXISTS clean_employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id TEXT NOT NULL UNIQUE,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL,
    department TEXT NOT NULL,
    position TEXT NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    hire_date DATE NOT NULL,
    status TEXT NOT NULL,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store department-wise aggregated employee data
CREATE TABLE IF NOT EXISTS department_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    department TEXT NOT NULL UNIQUE,
    employee_count INTEGER NOT NULL,
    avg_salary DECIMAL(10, 2) NOT NULL,
    total_salary DECIMAL(10, 2) NOT NULL,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ========== PRODUCT/INVENTORY TABLES ==========

-- Table to store raw product/inventory data as uploaded
CREATE TABLE IF NOT EXISTS raw_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id TEXT,
    product_name TEXT,
    category TEXT,
    sku TEXT,
    price TEXT,
    cost TEXT,
    stock_quantity TEXT,
    supplier TEXT,
    last_restocked TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store cleaned product/inventory data
CREATE TABLE IF NOT EXISTS clean_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id TEXT NOT NULL UNIQUE,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    sku TEXT NOT NULL UNIQUE,
    price DECIMAL(10, 2) NOT NULL,
    cost DECIMAL(10, 2) NOT NULL,
    stock_quantity INTEGER NOT NULL,
    supplier TEXT,
    last_restocked DATE,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store category-wise inventory stats
CREATE TABLE IF NOT EXISTS inventory_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL UNIQUE,
    product_count INTEGER NOT NULL,
    total_stock INTEGER NOT NULL,
    total_value DECIMAL(10, 2) NOT NULL,
    avg_price DECIMAL(10, 2) NOT NULL,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_clean_sales_date ON clean_sales(order_date);
CREATE INDEX IF NOT EXISTS idx_clean_sales_product ON clean_sales(product_name);
CREATE INDEX IF NOT EXISTS idx_clean_sales_category ON clean_sales(category);
CREATE INDEX IF NOT EXISTS idx_daily_sales_date ON daily_sales(sale_date);
CREATE INDEX IF NOT EXISTS idx_etl_logs_status ON etl_logs(status);
CREATE INDEX IF NOT EXISTS idx_etl_logs_run_id ON etl_logs(run_id);
CREATE INDEX IF NOT EXISTS idx_clean_employees_dept ON clean_employees(department);
CREATE INDEX IF NOT EXISTS idx_clean_employees_status ON clean_employees(status);
CREATE INDEX IF NOT EXISTS idx_clean_products_category ON clean_products(category);
CREATE INDEX IF NOT EXISTS idx_clean_products_stock ON clean_products(stock_quantity);
