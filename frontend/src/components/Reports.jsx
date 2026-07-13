import { motion } from 'framer-motion';
import { FileText, Download, Calendar, Filter } from 'lucide-react';
import { useState } from 'react';

const Reports = () => {
  const [dateRange, setDateRange] = useState({ start: '', end: '' });

  const handleGeneratePDF = () => {
    // Placeholder for PDF generation
    console.log('Generating PDF report...');
  };

  const handleExportCSV = () => {
    // Placeholder for CSV export
    console.log('Exporting CSV...');
  };

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h2 className="text-3xl font-bold text-dark-900 dark:text-white">Reports</h2>
        <p className="text-dark-600 dark:text-dark-400">Generate and export compliance reports</p>
      </motion.div>

      {/* Report Filters */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 }}
        className="glass-card p-6"
      >
        <h3 className="text-lg font-bold text-dark-900 dark:text-white mb-4">Generate Report</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-dark-600 dark:text-dark-400 mb-2">
              Start Date
            </label>
            <input
              type="date"
              value={dateRange.start}
              onChange={(e) => setDateRange({ ...dateRange, start: e.target.value })}
              className="w-full px-4 py-2 rounded-lg border border-dark-300 dark:border-dark-600 bg-white dark:bg-dark-800 text-dark-900 dark:text-white focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-dark-600 dark:text-dark-400 mb-2">
              End Date
            </label>
            <input
              type="date"
              value={dateRange.end}
              onChange={(e) => setDateRange({ ...dateRange, end: e.target.value })}
              className="w-full px-4 py-2 rounded-lg border border-dark-300 dark:border-dark-600 bg-white dark:bg-dark-800 text-dark-900 dark:text-white focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>
          <div className="flex items-end gap-2">
            <button
              onClick={handleGeneratePDF}
              className="flex-1 btn-primary flex items-center justify-center gap-2"
            >
              <FileText className="w-4 h-4" />
              Generate PDF
            </button>
            <button
              onClick={handleExportCSV}
              className="flex-1 btn-secondary flex items-center justify-center gap-2"
            >
              <Download className="w-4 h-4" />
              Export CSV
            </button>
          </div>
        </div>
      </motion.div>

      {/* Recent Reports */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
        className="glass-card p-6"
      >
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-bold text-dark-900 dark:text-white">Recent Reports</h3>
          <button className="flex items-center gap-2 text-sm text-primary-600 hover:text-primary-700">
            <Filter className="w-4 h-4" />
            Filter
          </button>
        </div>

        <div className="space-y-4">
          {[1, 2, 3].map((i) => (
            <div
              key={i}
              className="flex items-center justify-between p-4 bg-dark-50 dark:bg-dark-700/50 rounded-lg hover:bg-dark-100 dark:hover:bg-dark-700 transition-colors"
            >
              <div className="flex items-center gap-4">
                <div className="w-10 h-10 bg-red-100 dark:bg-red-900/20 rounded-lg flex items-center justify-center">
                  <FileText className="w-5 h-5 text-red-600 dark:text-red-400" />
                </div>
                <div>
                  <p className="font-medium text-dark-900 dark:text-white">
                    Compliance Report - {new Date().toLocaleDateString()}
                  </p>
                  <p className="text-sm text-dark-600 dark:text-dark-400">
                    Generated on {new Date().toLocaleString()}
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-2">
                <button className="p-2 rounded-lg hover:bg-dark-200 dark:hover:bg-dark-600 transition-colors">
                  <Download className="w-5 h-5 text-dark-600 dark:text-dark-400" />
                </button>
              </div>
            </div>
          ))}
        </div>
      </motion.div>

      {/* Report Template Preview */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.3 }}
        className="glass-card p-6"
      >
        <h3 className="text-lg font-bold text-dark-900 dark:text-white mb-4">Report Template Preview</h3>
        <div className="border border-dark-200 dark:border-dark-700 rounded-lg p-6 bg-white dark:bg-dark-800">
          <div className="text-center mb-6">
            <h4 className="text-2xl font-bold text-dark-900 dark:text-white">SafeVision AI</h4>
            <p className="text-dark-600 dark:text-dark-400">PPE Compliance Report</p>
          </div>
          
          <div className="grid grid-cols-2 gap-4 mb-6">
            <div>
              <p className="text-sm text-dark-600 dark:text-dark-400">Company Name</p>
              <p className="font-medium text-dark-900 dark:text-white">Your Company</p>
            </div>
            <div>
              <p className="text-sm text-dark-600 dark:text-dark-400">Report Date</p>
              <p className="font-medium text-dark-900 dark:text-white">{new Date().toLocaleDateString()}</p>
            </div>
          </div>

          <div className="border-t border-dark-200 dark:border-dark-700 pt-4 mb-4">
            <h5 className="font-bold text-dark-900 dark:text-white mb-2">Compliance Summary</h5>
            <div className="grid grid-cols-3 gap-4">
              <div className="text-center p-3 bg-green-50 dark:bg-green-900/20 rounded">
                <p className="text-2xl font-bold text-green-600 dark:text-green-400">85%</p>
                <p className="text-sm text-green-600 dark:text-green-400">Overall Compliance</p>
              </div>
              <div className="text-center p-3 bg-blue-50 dark:bg-blue-900/20 rounded">
                <p className="text-2xl font-bold text-blue-600 dark:text-blue-400">45</p>
                <p className="text-sm text-blue-600 dark:text-blue-400">Total Workers</p>
              </div>
              <div className="text-center p-3 bg-red-50 dark:bg-red-900/20 rounded">
                <p className="text-2xl font-bold text-red-600 dark:text-red-400">12</p>
                <p className="text-sm text-red-600 dark:text-red-400">Violations</p>
              </div>
            </div>
          </div>

          <div className="border-t border-dark-200 dark:border-dark-700 pt-4">
            <h5 className="font-bold text-dark-900 dark:text-white mb-2">Recommendations</h5>
            <ul className="list-disc list-inside text-sm text-dark-600 dark:text-dark-400 space-y-1">
              <li>Provide safety helmets to workers in Zone A</li>
              <li>Ensure all workers wear safety vests in construction areas</li>
              <li>Conduct regular safety training sessions</li>
            </ul>
          </div>
        </div>
      </motion.div>
    </div>
  );
};

export default Reports;
