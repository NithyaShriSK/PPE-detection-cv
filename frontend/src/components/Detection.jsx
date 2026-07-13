import { motion } from 'framer-motion';
import { Upload, Camera, Video, Image as ImageIcon } from 'lucide-react';
import { useState } from 'react';

const Detection = () => {
  const [activeTab, setActiveTab] = useState('image');
  const [selectedFile, setSelectedFile] = useState(null);
  const [processing, setProcessing] = useState(false);
  const [results, setResults] = useState(null);

  const handleFileSelect = (event) => {
    const file = event.target.files[0];
    setSelectedFile(file);
  };

  const handleUpload = async () => {
    if (!selectedFile) return;
    
    setProcessing(true);
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const endpoint = activeTab === 'image' ? '/upload-image' : '/upload-video';
      const response = await fetch(`/api${endpoint}`, {
        method: 'POST',
        body: formData,
      });
      const data = await response.json();
      setResults(data);
    } catch (error) {
      console.error('Upload error:', error);
    } finally {
      setProcessing(false);
    }
  };

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h2 className="text-3xl font-bold text-dark-900 dark:text-white">Detection</h2>
        <p className="text-dark-600 dark:text-dark-400">Upload images or videos for PPE detection</p>
      </motion.div>

      {/* Tabs */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 }}
        className="glass-card p-2 flex gap-2"
      >
        {[
          { id: 'image', icon: ImageIcon, label: 'Image Upload' },
          { id: 'video', icon: Video, label: 'Video Upload' },
          { id: 'webcam', icon: Camera, label: 'Live Webcam' }
        ].map((tab) => {
          const Icon = tab.icon;
          return (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex items-center gap-2 px-4 py-3 rounded-lg transition-all ${
                activeTab === tab.id
                  ? 'bg-primary-600 text-white'
                  : 'text-dark-600 dark:text-dark-300 hover:bg-dark-100 dark:hover:bg-dark-700'
              }`}
            >
              <Icon className="w-5 h-5" />
              <span className="font-medium">{tab.label}</span>
            </button>
          );
        })}
      </motion.div>

      {/* Upload Area */}
      {activeTab !== 'webcam' && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="glass-card p-8"
        >
          <div className="border-2 border-dashed border-dark-300 dark:border-dark-600 rounded-xl p-12 text-center hover:border-primary-500 transition-colors">
            <Upload className="w-16 h-16 mx-auto mb-4 text-dark-400" />
            <p className="text-lg font-medium text-dark-900 dark:text-white mb-2">
              Drop your {activeTab} here or click to browse
            </p>
            <p className="text-sm text-dark-600 dark:text-dark-400 mb-4">
              Supports {activeTab === 'image' ? 'JPG, PNG, WEBP' : 'MP4, AVI, MOV'}
            </p>
            <input
              type="file"
              accept={activeTab === 'image' ? 'image/*' : 'video/*'}
              onChange={handleFileSelect}
              className="hidden"
              id="file-upload"
            />
            <label
              htmlFor="file-upload"
              className="btn-primary cursor-pointer inline-block"
            >
              Select File
            </label>
          </div>

          {selectedFile && (
            <div className="mt-4 flex items-center justify-between p-4 bg-dark-50 dark:bg-dark-700/50 rounded-lg">
              <div className="flex items-center gap-3">
                {activeTab === 'image' ? <ImageIcon className="w-8 h-8 text-primary-600" /> : <Video className="w-8 h-8 text-primary-600" />}
                <div>
                  <p className="font-medium text-dark-900 dark:text-white">{selectedFile.name}</p>
                  <p className="text-sm text-dark-600 dark:text-dark-400">
                    {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
                  </p>
                </div>
              </div>
              <button
                onClick={handleUpload}
                disabled={processing}
                className="btn-primary"
              >
                {processing ? 'Processing...' : 'Start Detection'}
              </button>
            </div>
          )}
        </motion.div>
      )}

      {/* Webcam Placeholder */}
      {activeTab === 'webcam' && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="glass-card p-8"
        >
          <div className="aspect-video bg-dark-900 rounded-xl flex items-center justify-center">
            <div className="text-center">
              <Camera className="w-16 h-16 mx-auto mb-4 text-dark-600" />
              <p className="text-lg font-medium text-dark-300">Webcam feed will appear here</p>
              <p className="text-sm text-dark-500 mt-2">Click to start live detection</p>
            </div>
          </div>
        </motion.div>
      )}

      {/* Results */}
      {results && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass-card p-6"
        >
          <h3 className="text-xl font-bold text-dark-900 dark:text-white mb-4">Detection Results</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="p-4 bg-dark-50 dark:bg-dark-700/50 rounded-lg">
              <p className="text-sm text-dark-600 dark:text-dark-400">Total Workers</p>
              <p className="text-2xl font-bold text-dark-900 dark:text-white">{results.total_workers}</p>
            </div>
            <div className="p-4 bg-green-50 dark:bg-green-900/20 rounded-lg">
              <p className="text-sm text-green-600 dark:text-green-400">Safe Workers</p>
              <p className="text-2xl font-bold text-green-700 dark:text-green-300">{results.safe_workers}</p>
            </div>
            <div className="p-4 bg-red-50 dark:bg-red-900/20 rounded-lg">
              <p className="text-sm text-red-600 dark:text-red-400">Unsafe Workers</p>
              <p className="text-2xl font-bold text-red-700 dark:text-red-300">{results.unsafe_workers}</p>
            </div>
            <div className="p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
              <p className="text-sm text-blue-600 dark:text-blue-400">Compliance</p>
              <p className="text-2xl font-bold text-blue-700 dark:text-blue-300">
                {results.compliance_percentage.toFixed(1)}%
              </p>
            </div>
          </div>
        </motion.div>
      )}
    </div>
  );
};

export default Detection;
