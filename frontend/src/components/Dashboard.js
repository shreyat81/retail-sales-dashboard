import React, { useState, useEffect, forwardRef, useImperativeHandle } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
  Filler,
} from 'chart.js';
import { Bar, Line, Doughnut } from 'react-chartjs-2';
import { getSummary, getDailySales, getTopProducts, getCategoryBreakdown } from '../services/api';
import { 
  ChartBarIcon, 
  CurrencyDollarIcon,
  ShoppingCartIcon,
  UsersIcon,
  ArrowTrendingUpIcon,
  ArrowTrendingDownIcon,
  SunIcon,
  MoonIcon
} from '@heroicons/react/24/outline';
import { useTheme } from '../context/ThemeContext';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const Dashboard = forwardRef((props, ref) => {
  const { theme, toggleTheme } = useTheme();
  const [summary, setSummary] = useState(null);
  const [dailySales, setDailySales] = useState([]);
  const [topProducts, setTopProducts] = useState([]);
  const [categoryData, setCategoryData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    setLoading(true);
    try {
      const [summaryRes, dailyRes, productsRes, categoryRes] = await Promise.all([
        getSummary(),
        getDailySales(30),
        getTopProducts(8),
        getCategoryBreakdown(),
      ]);

      setSummary(summaryRes.data.data || summaryRes.data);
      setDailySales(Array.isArray(dailyRes.data.data) ? dailyRes.data.data : (Array.isArray(dailyRes.data) ? dailyRes.data : []));
      setTopProducts(Array.isArray(productsRes.data.data) ? productsRes.data.data : (Array.isArray(productsRes.data) ? productsRes.data : []));
      setCategoryData(Array.isArray(categoryRes.data.data) ? categoryRes.data.data : (Array.isArray(categoryRes.data) ? categoryRes.data : []));
    } catch (err) {
      console.error('Error loading data:', err);
    } finally {
      setLoading(false);
    }
  };

  useImperativeHandle(ref, () => ({
    refreshData: loadData
  }));

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="w-16 h-16 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-lg font-medium" style={{ color: 'var(--text-primary)' }}>Loading...</p>
        </div>
      </div>
    );
  }

  const stats = [
    {
      name: 'Total Revenue',
      value: summary?.total_revenue ? `$${Math.round(summary.total_revenue).toLocaleString()}` : '$0',
      change: '+12.5%',
      trend: 'up',
      icon: CurrencyDollarIcon,
      color: 'indigo'
    },
    {
      name: 'Total Orders',
      value: summary?.total_orders?.toLocaleString() || '0',
      change: '+8.3%',
      trend: 'up',
      icon: ShoppingCartIcon,
      color: 'emerald'
    },
    {
      name: 'Products',
      value: summary?.total_products?.toLocaleString() || '0',
      change: '-2.1%',
      trend: 'down',
      icon: ChartBarIcon,
      color: 'amber'
    },
    {
      name: 'Avg Order Value',
      value: summary?.average_order_value ? `$${Math.round(summary.average_order_value)}` : '$0',
      change: '+4.2%',
      trend: 'up',
      icon: UsersIcon,
      color: 'rose'
    },
  ];

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: true,
        position: 'top',
        labels: {
          padding: 15,
          font: { size: 12, weight: '500' },
          color: theme === 'dark' ? '#CBD5E1' : '#475569',
          usePointStyle: true,
        }
      },
      tooltip: {
        backgroundColor: theme === 'dark' ? 'rgba(30, 41, 59, 0.95)' : 'rgba(255, 255, 255, 0.95)',
        titleColor: theme === 'dark' ? '#F1F5F9' : '#0F172A',
        bodyColor: theme === 'dark' ? '#CBD5E1' : '#475569',
        borderColor: theme === 'dark' ? '#475569' : '#E2E8F0',
        borderWidth: 1,
        padding: 12,
        cornerRadius: 8,
        callbacks: {
          label: function(context) {
            let label = context.dataset.label || '';
            if (label) label += ': ';
            if (context.parsed && context.parsed.y !== null && context.parsed.y !== undefined) {
              label += '$' + Math.round(context.parsed.y).toLocaleString();
            }
            return label;
          }
        }
      }
    },
    scales: {
      y: {
        beginAtZero: true,
        grid: {
          color: theme === 'dark' ? 'rgba(51, 65, 85, 0.5)' : 'rgba(226, 232, 240, 0.8)',
          drawBorder: false,
        },
        ticks: {
          color: theme === 'dark' ? '#94A3B8' : '#64748B',
          font: { size: 11 },
          padding: 8,
        },
        border: { display: false },
      },
      x: {
        grid: { display: false },
        ticks: {
          color: theme === 'dark' ? '#94A3B8' : '#64748B',
          font: { size: 11 },
          padding: 8,
        },
        border: { display: false },
      }
    }
  };

  const barChartData = {
    labels: topProducts.map(p => p.product_name?.substring(0, 15) || 'Product'),
    datasets: [{
      label: 'Revenue',
      data: topProducts.map(p => p.total_revenue),
      backgroundColor: 'rgba(99, 102, 241, 0.8)',
      borderRadius: 6,
      barThickness: 40,
    }]
  };

  const lineChartData = {
    labels: dailySales.slice(-14).map(d => new Date(d.sale_date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })),
    datasets: [{
      label: 'Daily Revenue',
      data: dailySales.slice(-14).map(d => d.total_revenue),
      borderColor: 'rgb(99, 102, 241)',
      backgroundColor: 'rgba(99, 102, 241, 0.1)',
      fill: true,
      tension: 0.4,
      borderWidth: 2,
      pointRadius: 3,
      pointBackgroundColor: 'rgb(99, 102, 241)',
    }]
  };

  const doughnutData = {
    labels: categoryData.slice(0, 5).map(c => c.category),
    datasets: [{
      data: categoryData.slice(0, 5).map(c => c.total_revenue),
      backgroundColor: [
        'rgba(99, 102, 241, 0.9)',
        'rgba(16, 185, 129, 0.9)',
        'rgba(251, 191, 36, 0.9)',
        'rgba(244, 63, 94, 0.9)',
        'rgba(139, 92, 246, 0.9)',
      ],
      borderWidth: 0,
      hoverOffset: 10,
    }]
  };

  return (
    <div className="min-h-screen p-4 sm:p-6 lg:p-8" style={{ background: 'var(--bg-main)' }}>
      {/* Header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-8">
        <div>
          <h1 className="text-3xl font-bold" style={{ color: 'var(--text-primary)' }}>Analytics Dashboard</h1>
          <p className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>Welcome back! Here's your business overview</p>
        </div>
        <button 
          onClick={toggleTheme}
          className="p-3 rounded-lg transition-all duration-200 hover:scale-105"
          style={{ 
            background: 'var(--bg-card)', 
            border: '1px solid var(--border-color)',
            boxShadow: 'var(--shadow-sm)'
          }}
        >
          {theme === 'light' ? 
            <MoonIcon className="w-5 h-5" style={{ color: 'var(--text-primary)' }} /> : 
            <SunIcon className="w-5 h-5 text-yellow-400" />
          }
        </button>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {stats.map((stat, index) => {
          const Icon = stat.icon;
          const colorClasses = {
            indigo: 'bg-indigo-100 dark:bg-indigo-900/30 text-indigo-600 dark:text-indigo-400',
            emerald: 'bg-emerald-100 dark:bg-emerald-900/30 text-emerald-600 dark:text-emerald-400',
            amber: 'bg-amber-100 dark:bg-amber-900/30 text-amber-600 dark:text-amber-400',
            rose: 'bg-rose-100 dark:bg-rose-900/30 text-rose-600 dark:text-rose-400',
          };
          
          return (
            <div 
              key={index}
              className="p-6 rounded-xl transition-all duration-200 hover:scale-105"
              style={{ 
                background: 'var(--bg-card)',
                border: '1px solid var(--border-color)',
                boxShadow: 'var(--shadow-md)'
              }}
            >
              <div className="flex items-start justify-between mb-4">
                <div className={`p-3 rounded-lg ${colorClasses[stat.color]}`}>
                  <Icon className="w-6 h-6" />
                </div>
                <div className={`flex items-center gap-1 px-2 py-1 rounded-full text-xs font-semibold ${
                  stat.trend === 'up' 
                    ? 'bg-emerald-100 dark:bg-emerald-900/30 text-emerald-700 dark:text-emerald-400' 
                    : 'bg-rose-100 dark:bg-rose-900/30 text-rose-700 dark:text-rose-400'
                }`}>
                  {stat.trend === 'up' ? 
                    <ArrowTrendingUpIcon className="w-3 h-3" /> : 
                    <ArrowTrendingDownIcon className="w-3 h-3" />
                  }
                  {stat.change}
                </div>
              </div>
              <p className="text-sm font-medium mb-1" style={{ color: 'var(--text-secondary)' }}>{stat.name}</p>
              <p className="text-2xl font-bold" style={{ color: 'var(--text-primary)' }}>{stat.value}</p>
            </div>
          );
        })}
      </div>

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Bar Chart */}
        <div 
          className="lg:col-span-2 p-6 rounded-xl"
          style={{ 
            background: 'var(--bg-card)',
            border: '1px solid var(--border-color)',
            boxShadow: 'var(--shadow-md)'
          }}
        >
          <h3 className="text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>Top Products</h3>
          <div className="h-80">
            {topProducts.length > 0 ? (
              <Bar data={barChartData} options={chartOptions} />
            ) : (
              <div className="flex items-center justify-center h-full" style={{ color: 'var(--text-secondary)' }}>
                No data available
              </div>
            )}
          </div>
        </div>

        {/* Doughnut Chart */}
        <div 
          className="p-6 rounded-xl"
          style={{ 
            background: 'var(--bg-card)',
            border: '1px solid var(--border-color)',
            boxShadow: 'var(--shadow-md)'
          }}
        >
          <h3 className="text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>Categories</h3>
          <div className="h-80 flex items-center justify-center">
            {categoryData.length > 0 ? (
              <Doughnut 
                data={doughnutData} 
                options={{
                  ...chartOptions,
                  cutout: '65%',
                  plugins: {
                    ...chartOptions.plugins,
                    legend: {
                      ...chartOptions.plugins.legend,
                      position: 'bottom',
                    }
                  }
                }} 
              />
            ) : (
              <div style={{ color: 'var(--text-secondary)' }}>No data available</div>
            )}
          </div>
        </div>

        {/* Line Chart */}
        <div 
          className="lg:col-span-3 p-6 rounded-xl"
          style={{ 
            background: 'var(--bg-card)',
            border: '1px solid var(--border-color)',
            boxShadow: 'var(--shadow-md)'
          }}
        >
          <h3 className="text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>Revenue Trend (Last 14 Days)</h3>
          <div className="h-80">
            {dailySales.length > 0 ? (
              <Line data={lineChartData} options={chartOptions} />
            ) : (
              <div className="flex items-center justify-center h-full" style={{ color: 'var(--text-secondary)' }}>
                No data available
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
});

Dashboard.displayName = 'Dashboard';

export default Dashboard;
