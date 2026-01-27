import { useState, useEffect } from 'react';
import Head from 'next/head';
import Layout from '../../components/Layout';

export default function Settings() {
  const [settings, setSettings] = useState({ online_mode: false, ollama_model: 'llama3' });
  const [mode, setMode] = useState('offline'); // offline, scraping, online
  const [apiKeys, setApiKeys] = useState({});
  const [newApiKey, setNewApiKey] = useState({ service: '', key: '' });
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');

  useEffect(() => {
    // Load settings
    fetch('http://localhost:8000/settings')
      .then(res => res.json())
      .then(data => {
        setSettings(data);
        // Determine mode from online_mode setting
        const mode = data.online_mode ? 'scraping' : 'offline';
        setMode(mode);
        setLoading(false);
      });

    // Load API keys
    fetch('http://localhost:8000/api/keys')
      .then(res => res.json())
      .then(data => setApiKeys(data))
      .catch(err => console.log('API keys not available'));
  }, []);

  const handleModeChange = (newMode: string) => {
    setMode(newMode);
    // Update online_mode setting based on mode
    const online_mode = newMode !== 'offline';
    setSettings({...settings, online_mode});
  };

  const handleSave = async () => {
    try {
      // Save settings
      const res = await fetch(`http://localhost:8000/settings?online_mode=${settings.online_mode}&ollama_model=${settings.ollama_model}`, {
        method: 'POST',
      });
      
      if (res.ok) {
        // Update mode on backend
        await fetch('http://localhost:8000/api/mode', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ mode })
        });
        
        setMessage('Settings saved successfully!');
        setTimeout(() => setMessage(''), 3000);
      }
    } catch (e) {
      setMessage('Error saving settings');
    }
  };

  const handleAddApiKey = async () => {
    if (!newApiKey.service || !newApiKey.key) return;
    
    try {
      const res = await fetch('http://localhost:8000/api/keys', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newApiKey)
      });
      
      if (res.ok) {
        const updatedKeys = await fetch('http://localhost:8000/api/keys').then(r => r.json());
        setApiKeys(updatedKeys);
        setNewApiKey({ service: '', key: '' });
        setMessage('API key added successfully!');
        setTimeout(() => setMessage(''), 3000);
      }
    } catch (e) {
      setMessage('Error adding API key');
    }
  };

  const handleDeleteApiKey = async (service: string, keyName: string) => {
    try {
      const res = await fetch(`http://localhost:8000/api/keys/${service}/${keyName}`, {
        method: 'DELETE'
      });
      
      if (res.ok) {
        const updatedKeys = await fetch('http://localhost:8000/api/keys').then(r => r.json());
        setApiKeys(updatedKeys);
        setMessage('API key deleted successfully!');
        setTimeout(() => setMessage(''), 3000);
      }
    } catch (e) {
      setMessage('Error deleting API key');
    }
  };

  if (loading) return <div className="p-10 text-white">Loading...</div>;

  return (
    <div className="min-h-screen bg-gray-900 text-gray-100 p-8">
      <Head>
        <title>Settings - AI Stock Platform</title>
      </Head>
      
      <div className="max-w-4xl mx-auto space-y-8">
        <h1 className="text-3xl font-bold">System Settings</h1>
        
        {/* Mode Selection */}
        <div className="bg-gray-800 p-6 rounded-lg shadow-lg">
          <h2 className="text-xl font-semibold mb-4">Operating Mode</h2>
          <div className="space-y-3">
            <label className="flex items-center space-x-3 cursor-pointer">
              <input
                type="radio"
                name="mode"
                value="offline"
                checked={mode === 'offline'}
                onChange={(e) => handleModeChange(e.target.value)}
                className="w-4 h-4 text-blue-600"
              />
              <div>
                <div className="font-medium">Offline Mode</div>
                <div className="text-sm text-gray-400">No network access. Uses only cached data.</div>
              </div>
            </label>
            
            <label className="flex items-center space-x-3 cursor-pointer">
              <input
                type="radio"
                name="mode"
                value="scraping"
                checked={mode === 'scraping'}
                onChange={(e) => handleModeChange(e.target.value)}
                className="w-4 h-4 text-blue-600"
              />
              <div>
                <div className="font-medium">Scraping Mode</div>
                <div className="text-sm text-gray-400">Local scraping of public websites (Screener.in, Yahoo Finance).</div>
              </div>
            </label>
            
            <label className="flex items-center space-x-3 cursor-pointer">
              <input
                type="radio"
                name="mode"
                value="online"
                checked={mode === 'online'}
                onChange={(e) => handleModeChange(e.target.value)}
                className="w-4 h-4 text-blue-600"
              />
              <div>
                <div className="font-medium">Online Mode</div>
                <div className="text-sm text-gray-400">Full API access with enhanced data providers.</div>
              </div>
            </label>
          </div>
        </div>

        {/* API Keys Management */}
        {mode === 'online' && (
          <div className="bg-gray-800 p-6 rounded-lg shadow-lg">
            <h2 className="text-xl font-semibold mb-4">API Keys</h2>
            
            <div className="space-y-4">
              {Object.entries(apiKeys).map(([service, keys]) => (
                <div key={service} className="bg-gray-700 p-4 rounded">
                  <h3 className="font-medium mb-2">{service}</h3>
                  <div className="space-y-2">
                    {Object.keys(keys).map((keyName) => (
                      <div key={keyName} className="flex items-center justify-between">
                        <span className="text-sm text-gray-300">{keyName}</span>
                        <button
                          onClick={() => handleDeleteApiKey(service, keyName)}
                          className="text-red-400 hover:text-red-300 text-sm"
                        >
                          Delete
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
              
              <div className="border-t border-gray-700 pt-4">
                <h3 className="font-medium mb-3">Add New API Key</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                  <input
                    type="text"
                    placeholder="Service (e.g., AlphaVantage)"
                    value={newApiKey.service}
                    onChange={(e) => setNewApiKey({...newApiKey, service: e.target.value})}
                    className="bg-gray-700 border border-gray-600 rounded p-2 text-white"
                  />
                  <input
                    type="password"
                    placeholder="API Key"
                    value={newApiKey.key}
                    onChange={(e) => setNewApiKey({...newApiKey, key: e.target.value})}
                    className="bg-gray-700 border border-gray-600 rounded p-2 text-white"
                  />
                </div>
                <button
                  onClick={handleAddApiKey}
                  className="mt-3 bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded"
                >
                  Add Key
                </button>
              </div>
            </div>
          </div>
        )}

        {/* AI Model Settings */}
        <div className="bg-gray-800 p-6 rounded-lg shadow-lg">
          <h2 className="text-xl font-semibold mb-4">AI Model</h2>
          <div>
            <label className="block text-sm font-medium mb-2">Ollama Model</label>
            <input 
              type="text" 
              value={settings.ollama_model}
              onChange={(e) => setSettings({...settings, ollama_model: e.target.value})}
              className="w-full bg-gray-700 border border-gray-600 rounded p-2 text-white focus:outline-none focus:border-blue-500"
              placeholder="e.g. llama3, mistral, gemma"
            />
            <p className="text-sm text-gray-400 mt-1">Local AI model for analysis and insights.</p>
          </div>
        </div>

        {/* Status Information */}
        <div className="bg-gray-800 p-6 rounded-lg shadow-lg">
          <h2 className="text-xl font-semibold mb-4">Status</h2>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between">
              <span>Current Mode:</span>
              <span className={`font-medium ${
                mode === 'offline' ? 'text-gray-400' :
                mode === 'scraping' ? 'text-yellow-400' :
                'text-green-400'
              }`}>
                {mode.toUpperCase()}
              </span>
            </div>
            <div className="flex justify-between">
              <span>Internet Access:</span>
              <span className={mode === 'offline' ? 'text-gray-400' : 'text-green-400'}>
                {mode === 'offline' ? 'DISABLED' : 'ENABLED'}
              </span>
            </div>
            <div className="flex justify-between">
              <span>API Providers:</span>
              <span className={mode === 'online' ? 'text-green-400' : 'text-gray-400'}>
                {mode === 'online' ? 'ACTIVE' : 'DISABLED'}
              </span>
            </div>
          </div>
        </div>

        {/* Save Button */}
        <div className="flex items-center space-x-4">
          <button 
            onClick={handleSave}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-2 rounded transition-colors"
          >
            Save Settings
          </button>
          {message && <span className="text-green-400">{message}</span>}
        </div>
      </div>
    </div>
  );
}