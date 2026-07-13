import { motion } from 'framer-motion';
import { PieChart, Pie, Cell, BarChart, Bar, LineChart, Line, AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const Analytics = () => {
  // Sample data - will be replaced with API data
  const safeUnsafeData = [
    { name: 'Safe', value: 75, color: '#22c55e' },
    { name: 'Unsafe', value: 25, color: '#ef4444' }
  ];

  const violationData = [
    { name: 'Helmet', count: 15 },
    { name: 'Vest', count: 12 },
    { name: 'Mask', count: 8 },
    { name: 'Gloves', count: 10 },
    { name: 'Goggles', count: 5 }
  ];

  const complianceTrendData = [
    { date: 'Mon', compliance: 85 },
    { date: 'Tue', compliance: 88 },
    { date: 'Wed', compliance: 82 },
    { date: 'Thu', compliance: 90 },
    { date: 'Fri', compliance: 87 },
    { date: 'Sat', compliance: 92 },
    { date: 'Sun', compliance: 89 }
  ];

  const dailyViolationsData = [
    { date: 'Mon', violations: 5 },
    { date: 'Tue', violations: 3 },
    { date: 'Wed', violations: 7 },
    { date: 'Thu', violations: 4 },
    { date: 'Fri', violations: 6 },
    { date: 'Sat', violations: 2 },
    { date: 'Sun', violations: 3 }
  ];

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h2 className="text-3xl font-bold text-dark-900 dark:text-white">Analytics</h2>
        <p className="text-dark-600 dark:text-dark-400">PPE compliance analytics and trends</p>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Safe vs Unsafe Pie Chart */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="glass-card p-6"
        >
          <h3 className="text-xl font-bold text-dark-900 dark:text-white mb-4">Safe vs Unsafe Workers</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={safeUnsafeData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {safeUnsafeData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </motion.div>

        {/* Violation Types Bar Chart */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="glass-card p-6"
        >
          <h3 className="text-xl font-bold text-dark-900 dark:text-white mb-4">Violation Types</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={violationData}>
              <CartesianGrid strokeDasharray="3 3" className="stroke-dark-200 dark:stroke-dark-700" />
              <XAxis dataKey="name" className="fill-dark-600 dark:fill-dark-400" />
              <YAxis className="fill-dark-600 dark:fill-dark-400" />
              <Tooltip />
              <Bar dataKey="count" fill="#3b82f6" />
            </BarChart>
          </ResponsiveContainer>
        </motion.div>

        {/* Compliance Trend Line Chart */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="glass-card p-6"
        >
          <h3 className="text-xl font-bold text-dark-900 dark:text-white mb-4">Compliance Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={complianceTrendData}>
              <CartesianGrid strokeDasharray="3 3" className="stroke-dark-200 dark:stroke-dark-700" />
              <XAxis dataKey="date" className="fill-dark-600 dark:fill-dark-400" />
              <YAxis className="fill-dark-600 dark:fill-dark-400" />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="compliance" stroke="#3b82f6" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </motion.div>

        {/* Daily Violations Area Chart */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="glass-card p-6"
        >
          <h3 className="text-xl font-bold text-dark-900 dark:text-white mb-4">Daily Violations</h3>
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={dailyViolationsData}>
              <CartesianGrid strokeDasharray="3 3" className="stroke-dark-200 dark:stroke-dark-700" />
              <XAxis dataKey="date" className="fill-dark-600 dark:fill-dark-400" />
              <YAxis className="fill-dark-600 dark:fill-dark-400" />
              <Tooltip />
              <Area type="monotone" dataKey="violations" stroke="#ef4444" fill="#ef4444" fillOpacity={0.3} />
            </AreaChart>
          </ResponsiveContainer>
        </motion.div>
      </div>
    </div>
  );
};

export default Analytics;
