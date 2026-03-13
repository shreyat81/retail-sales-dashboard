import React, { useState, useRef } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';
import FileUpload from './components/FileUpload';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  // eslint-disable-next-line no-unused-vars
  const [uploadedFile, setUploadedFile] = useState(null);
  const dashboardRef = useRef(null);

  const handleUploadSuccess = (file) => {
    setUploadedFile(file);
    setActiveTab('dashboard');
    // Trigger dashboard refresh after switching tabs
    setTimeout(() => {
      if (dashboardRef.current) {
        dashboardRef.current.refreshData();
      }
    }, 100);
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>📊 Business Data Analytics Dashboard</h1>
        <nav className="nav-tabs">
          <button 
            className={activeTab === 'dashboard' ? 'active' : ''}
            onClick={() => setActiveTab('dashboard')}
          >
            📊 Dashboard
          </button>
          <button 
            className={activeTab === 'upload' ? 'active' : ''}
            onClick={() => setActiveTab('upload')}
          >
            📤 Upload Data
          </button>
        </nav>
      </header>

      <main className="main-content">
        {activeTab === 'dashboard' && <Dashboard ref={dashboardRef} />}
        {activeTab === 'upload' && (
          <FileUpload onUploadSuccess={handleUploadSuccess} />
        )}
      </main>

      <footer className="app-footer">
        <p>Automated ETL Pipeline for Multi-Format Business Data</p>
      </footer>
    </div>
  );
}

export default App;