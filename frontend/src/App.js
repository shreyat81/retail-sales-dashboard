import React, { useState, useRef } from 'react';
import Sidebar from './components/Sidebar';
import Dashboard from './components/Dashboard';
import FileUpload from './components/FileUpload';
import UploadedFiles from './components/UploadedFiles';
import { Bars3Icon } from '@heroicons/react/24/outline';

function App() {
  const [activeView, setActiveView] = useState('dashboard');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const dashboardRef = useRef(null);

  const handleUploadSuccess = (file) => {
    // Switch to dashboard view
    setActiveView('dashboard');
    // Refresh dashboard data to show newly uploaded analytics
    setTimeout(() => {
      if (dashboardRef.current) {
        dashboardRef.current.refreshData();
      }
    }, 500);
  };

  const renderView = () => {
    switch (activeView) {
      case 'dashboard':
        return <Dashboard ref={dashboardRef} />;
      case 'upload':
        return <FileUpload onUploadSuccess={handleUploadSuccess} />;
      case 'files':
        return <UploadedFiles />;
      case 'settings':
        return (
          <div className="min-h-screen p-8" style={{ background: 'var(--bg-main)' }}>
            <div className="max-w-2xl mx-auto p-8 rounded-xl" style={{ background: 'var(--bg-card)', border: '1px solid var(--border-color)' }}>
              <h2 className="text-2xl font-bold mb-4" style={{ color: 'var(--text-primary)' }}>Settings</h2>
              <p style={{ color: 'var(--text-secondary)' }}>Settings panel coming soon...</p>
            </div>
          </div>
        );
      default:
        return <Dashboard ref={dashboardRef} />;
    }
  };

  return (
    <div className="flex min-h-screen" style={{ background: 'var(--bg-main)' }}>
      {/* Sidebar */}
      <Sidebar
        activeView={activeView}
        setActiveView={setActiveView}
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
      />

      {/* Main Content */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Mobile Header */}
        <header className="lg:hidden sticky top-0 z-30 p-4 flex items-center gap-4" style={{ 
          background: 'var(--bg-card)', 
          borderBottom: '1px solid var(--border-color)',
          boxShadow: 'var(--shadow-sm)'
        }}>
          <button
            onClick={() => setSidebarOpen(true)}
            className="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
          >
            <Bars3Icon className="w-6 h-6" style={{ color: 'var(--text-primary)' }} />
          </button>
          <h1 className="text-lg font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
            DataViz Pro
          </h1>
        </header>

        {/* Main Content Area */}
        <main className="flex-1 overflow-auto">
          {renderView()}
        </main>
      </div>
    </div>
  );
}

export default App;
