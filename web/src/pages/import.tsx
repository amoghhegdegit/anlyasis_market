import { useState } from 'react';
import Head from 'next/head';

export default function Import() {
  const [ticker, setTicker] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState('');

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = async () => {
    if (!ticker || !file) {
      setStatus('Please provide both ticker symbol and file.');
      return;
    }

    const formData = new FormData();
    formData.append('file', file);
    
    try {
      setStatus('Uploading...');
      const res = await fetch(`http://localhost:8000/upload?ticker=${ticker}`, {
        method: 'POST',
        body: formData,
      });
      const data = await res.json();
      if (data.status === 'success') {
        setStatus(`Success: ${data.message}`);
      } else {
        setStatus(`Error: ${data.message}`);
      }
    } catch (e) {
      setStatus('Upload failed.');
    }
  };

  return (
    <div className="min-h-screen bg-gray-900 text-gray-100 p-8">
      <Head>
        <title>Import Data - AI Stock Platform</title>
      </Head>
      
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">Import Historical Data</h1>
        
        <div className="bg-gray-800 p-6 rounded-lg shadow-lg space-y-6">
          <p className="text-gray-400">
            Upload CSV files for offline analysis. The CSV must contain columns: <code className="text-blue-400">Date, Open, High, Low, Close, Volume</code>.
          </p>

          <div>
            <label className="block text-sm font-medium mb-2">Ticker Symbol</label>
            <input 
              type="text" 
              value={ticker}
              onChange={(e) => setTicker(e.target.value.toUpperCase())}
              className="w-full bg-gray-700 border border-gray-600 rounded p-2 text-white"
              placeholder="e.g. AAPL"
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">CSV File</label>
            <input 
              type="file" 
              accept=".csv"
              onChange={handleFileChange}
              className="block w-full text-sm text-gray-400
                file:mr-4 file:py-2 file:px-4
                file:rounded-full file:border-0
                file:text-sm file:font-semibold
                file:bg-blue-600 file:text-white
                hover:file:bg-blue-700"
            />
          </div>

          <div className="pt-4">
            <button 
              onClick={handleUpload}
              className="bg-green-600 hover:bg-green-700 text-white px-6 py-2 rounded transition-colors"
            >
              Upload Data
            </button>
            {status && <div className="mt-4 p-3 bg-gray-700 rounded text-sm">{status}</div>}
          </div>

        </div>
      </div>
    </div>
  );
}
