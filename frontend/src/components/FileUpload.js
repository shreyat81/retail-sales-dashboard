import React, { useState } from 'react';
import { ArrowUpTrayIcon, DocumentIcon, CheckCircleIcon, XCircleIcon } from '@heroicons/react/24/outline';
import { uploadFile } from '../services/api';

const FileUpload = ({ onUploadSuccess }) => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState('');
  const [dragActive, setDragActive] = useState(false);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setMessage({ type: 'error', text: 'Please select a file first' });
      return;
    }

    setUploading(true);
    setMessage('');

    try {
      // Upload the file
      const uploadResponse = await uploadFile(file);
      const uploadedFilename = uploadResponse.data?.data?.filename || uploadResponse.data?.filename;
      
      setMessage({ type: 'success', text: 'File uploaded! Processing data...' });
      
      // Automatically trigger ETL pipeline
      if (uploadedFilename) {
        try {
          const etlResponse = await fetch('http://localhost:5001/api/etl/trigger', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ filename: uploadedFilename })
          });
          
          const etlData = await etlResponse.json();
          
          if (etlResponse.ok) {
            setMessage({ type: 'success', text: 'Data processed successfully! Redirecting to dashboard...' });
            setFile(null);
            setTimeout(() => {
              if (onUploadSuccess) onUploadSuccess(file);
            }, 1000);
          } else {
            // More detailed error message
            const errorMsg = etlData.message || 'ETL processing failed';
            
            // Check if it's a column validation error
            if (errorMsg.includes('Missing columns') || errorMsg.includes('required sales columns')) {
              setMessage({ 
                type: 'error', 
                text: '⚠️ Wrong file type! This file is not sales data. Please upload a SALES dataset with columns: order_id, order_date, product_name, category, quantity, price. Try "sample_dataset_sales_2024.csv" instead.' 
              });
            } else {
              setMessage({ type: 'error', text: `Processing failed: ${errorMsg}` });
            }
          }
        } catch (etlError) {
          console.error('ETL Error:', etlError);
          setMessage({ 
            type: 'error', 
            text: 'Upload successful but ETL processing failed. Make sure you uploaded SALES data (not inventory/employee/finance data).' 
          });
        }
      }
    } catch (error) {
      setMessage({ type: 'error', text: error.response?.data?.error || 'Upload failed' });
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="min-h-screen p-4 sm:p-6 lg:p-8" style={{ background: 'var(--bg-main)' }}>
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>Upload Data</h1>
        <p className="mb-2" style={{ color: 'var(--text-secondary)' }}>Upload CSV or JSON files to analyze</p>
        
        {/* Important Notice */}
        <div className="mb-6 p-4 rounded-lg border-l-4 border-indigo-600" style={{ 
          background: 'var(--bg-card)',
          borderRight: '1px solid var(--border-color)',
          borderTop: '1px solid var(--border-color)',
          borderBottom: '1px solid var(--border-color)'
        }}>
          <p className="text-sm font-semibold text-indigo-600 mb-1">📊 Sales Data Only</p>
          <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>
            This ETL pipeline processes <strong>sales transaction data</strong> only. 
            Required columns: order_id, order_date, product_name, category, quantity, price.
            <br />
            <span className="text-indigo-600 font-medium">Recommended: sample_dataset_sales_2024.csv</span>
          </p>
        </div>

        {/* Upload Area */}
        <div
          className={`relative p-8 rounded-xl border-2 border-dashed transition-all duration-200 ${
            dragActive ? 'border-indigo-600 bg-indigo-50 dark:bg-indigo-900/20' : ''
          }`}
          style={{ 
            background: 'var(--bg-card)',
            borderColor: dragActive ? '#4F46E5' : 'var(--border-color)',
            boxShadow: 'var(--shadow-md)'
          }}
          onDragEnter={handleDrag}
          onDragLeave={handleDrag}
          onDragOver={handleDrag}
          onDrop={handleDrop}
        >
          <input
            type="file"
            onChange={handleChange}
            accept=".csv,.json"
            className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
          />
          
          <div className="text-center">
            <ArrowUpTrayIcon className="w-16 h-16 mx-auto mb-4 text-indigo-600" />
            <h3 className="text-lg font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>
              {file ? file.name : 'Drop your file here'}
            </h3>
            <p className="text-sm mb-4" style={{ color: 'var(--text-secondary)' }}>
              or click to browse
            </p>
            <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>
              Supports: CSV, JSON
            </p>
          </div>
        </div>

        {/* Selected File */}
        {file && (
          <div className="mt-6 p-4 rounded-lg flex items-center justify-between" style={{ 
            background: 'var(--bg-card)',
            border: '1px solid var(--border-color)'
          }}>
            <div className="flex items-center gap-3">
              <DocumentIcon className="w-8 h-8 text-indigo-600" />
              <div>
                <p className="font-medium" style={{ color: 'var(--text-primary)' }}>{file.name}</p>
                <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
                  {(file.size / 1024).toFixed(2)} KB
                </p>
              </div>
            </div>
            <button
              onClick={() => setFile(null)}
              className="p-2 rounded-lg hover:bg-red-100 dark:hover:bg-red-900/30 transition-colors"
            >
              <XCircleIcon className="w-6 h-6 text-red-600" />
            </button>
          </div>
        )}

        {/* Upload Button */}
        <button
          onClick={handleUpload}
          disabled={!file || uploading}
          className="w-full mt-6 px-6 py-3 rounded-lg font-semibold text-white transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed hover:shadow-lg"
          style={{
            background: file && !uploading ? 'linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%)' : '#9CA3AF',
          }}
        >
          {uploading ? 'Uploading...' : 'Upload File'}
        </button>

        {/* Message */}
        {message && (
          <div className={`mt-6 p-4 rounded-lg flex items-center gap-3 ${
            message.type === 'success' 
              ? 'bg-emerald-100 dark:bg-emerald-900/30 text-emerald-800 dark:text-emerald-300' 
              : 'bg-red-100 dark:bg-red-900/30 text-red-800 dark:text-red-300'
          }`}>
            {message.type === 'success' ? (
              <CheckCircleIcon className="w-6 h-6" />
            ) : (
              <XCircleIcon className="w-6 h-6" />
            )}
            <p className="font-medium">{message.text}</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default FileUpload;
