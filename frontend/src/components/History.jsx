import { motion } from 'framer-motion';
import { Clock, ShieldCheck, ShieldAlert, AlertTriangle } from 'lucide-react';
import { useState, useEffect } from 'react';
import api from '../api/axios';

const History = () => {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      const response = await api.get('/history');
      setHistory(response.data);
    } catch (error) {
      console.error('Error fetching history:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'safe':
        return <ShieldCheck className="w-5 h-5 text-green-500" />;
      case 'warning':
        return <AlertTriangle className="w-5 h-5 text-orange-500" />;
      case 'unsafe':
        return <ShieldAlert className="w-5 h-5 text-red-500" />;
      default:
        return null;
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'safe':
        return 'bg-green-100 text-green-700';
      case 'warning':
        return 'bg-orange-100 text-orange-700';
      case 'unsafe':
        return 'bg-red-100 text-red-700';
      default:
        return 'bg-gray-100 text-gray-700';
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h2 className="text-3xl font-bold text-dark-900 dark:text-white">Detection History</h2>
        <p className="text-dark-600 dark:text-dark-400">View past detection results</p>
      </motion.div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 }}
        className="glass-card"
      >
        <div className="p-6">
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-dark-200 dark:border-dark-700">
                  <th className="text-left py-3 px-4 font-medium text-dark-600 dark:text-dark-400">
                    ID
                  </th>
                  <th className="text-left py-3 px-4 font-medium text-dark-600 dark:text-dark-400">
                    Type
                  </th>
                  <th className="text-left py-3 px-4 font-medium text-dark-600 dark:text-dark-400">
                    Workers
                  </th>
                  <th className="text-left py-3 px-4 font-medium text-dark-600 dark:text-dark-400">
                    Compliance
                  </th>
                  <th className="text-left py-3 px-4 font-medium text-dark-600 dark:text-dark-400">
                    Status
                  </th>
                  <th className="text-left py-3 px-4 font-medium text-dark-600 dark:text-dark-400">
                    Date
                  </th>
                </tr>
              </thead>
              <tbody>
                {history.length === 0 ? (
                  <tr>
                    <td colSpan="6" className="text-center py-8 text-dark-600 dark:text-dark-400">
                      No detection history available
                    </td>
                  </tr>
                ) : (
                  history.map((item, index) => (
                    <tr
                      key={item.id || index}
                      className="border-b border-dark-100 dark:border-dark-800 hover:bg-dark-50 dark:hover:bg-dark-700/30 transition-colors"
                    >
                      <td className="py-4 px-4">
                        <span className="font-mono text-sm text-dark-900 dark:text-white">
                          #{item.id?.slice(0, 8) || 'N/A'}
                        </span>
                      </td>
                      <td className="py-4 px-4">
                        <span className="capitalize text-dark-900 dark:text-white">
                          {item.detection_type}
                        </span>
                      </td>
                      <td className="py-4 px-4">
                        <div className="flex items-center gap-2">
                          <span className="font-medium text-dark-900 dark:text-white">
                            {item.total_workers}
                          </span>
                          <span className="text-sm text-dark-600 dark:text-dark-400">
                            ({item.safe_workers} safe, {item.unsafe_workers} unsafe)
                          </span>
                        </div>
                      </td>
                      <td className="py-4 px-4">
                        <div className="flex items-center gap-2">
                          <div className="w-24 h-2 bg-dark-200 dark:bg-dark-700 rounded-full overflow-hidden">
                            <div
                              className="h-full bg-primary-600"
                              style={{ width: `${item.compliance_percentage}%` }}
                            ></div>
                          </div>
                          <span className="text-sm font-medium text-dark-900 dark:text-white">
                            {item.compliance_percentage.toFixed(1)}%
                          </span>
                        </div>
                      </td>
                      <td className="py-4 px-4">
                        <span className={`px-3 py-1 rounded-full text-sm font-medium ${getStatusColor(
                          item.compliance_percentage > 90 ? 'safe' : 
                          item.compliance_percentage >= 70 ? 'warning' : 'unsafe'
                        )}`}>
                          {item.compliance_percentage > 90 ? 'Safe' : 
                           item.compliance_percentage >= 70 ? 'Warning' : 'Unsafe'}
                        </span>
                      </td>
                      <td className="py-4 px-4">
                        <div className="flex items-center gap-2 text-sm text-dark-600 dark:text-dark-400">
                          <Clock className="w-4 h-4" />
                          {new Date(item.timestamp).toLocaleDateString()}
                        </div>
                      </td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>
        </div>
      </motion.div>
    </div>
  );
};

export default History;
