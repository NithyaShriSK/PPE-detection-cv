import { motion } from 'framer-motion';
import { Users, ShieldAlert, ShieldCheck, TrendingUp, Activity, AlertTriangle } from 'lucide-react';
import { useState, useEffect } from 'react';
import api from '../api/axios';

const Dashboard = () => {
  const [stats, setStats] = useState({
    total_workers: 0,
    safe_workers: 0,
    unsafe_workers: 0,
    todays_violations: 0,
    compliance_percentage: 0,
    detection_accuracy: 0,
    live_detection_status: false
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardStats();
  }, []);

  const fetchDashboardStats = async () => {
    try {
      const response = await api.get('/dashboard');
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching dashboard stats:', error);
    } finally {
      setLoading(false);
    }
  };

  const statCards = [
    {
      title: 'Total Workers',
      value: stats.total_workers,
      icon: Users,
      color: 'bg-blue-500',
      change: '+12%'
    },
    {
      title: 'Safe Workers',
      value: stats.safe_workers,
      icon: ShieldCheck,
      color: 'bg-green-500',
      change: '+8%'
    },
    {
      title: 'Unsafe Workers',
      value: stats.unsafe_workers,
      icon: ShieldAlert,
      color: 'bg-red-500',
      change: '-5%'
    },
    {
      title: "Today's Violations",
      value: stats.todays_violations,
      icon: AlertTriangle,
      color: 'bg-orange-500',
      change: '-15%'
    },
    {
      title: 'Compliance %',
      value: `${stats.compliance_percentage.toFixed(1)}%`,
      icon: TrendingUp,
      color: 'bg-purple-500',
      change: '+3%'
    },
    {
      title: 'Detection Accuracy',
      value: `${stats.detection_accuracy.toFixed(1)}%`,
      icon: Activity,
      color: 'bg-cyan-500',
      change: '+2%'
    }
  ];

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
        className="flex items-center justify-between"
      >
        <div>
          <h2 className="text-3xl font-bold text-dark-900 dark:text-white">Dashboard</h2>
          <p className="text-dark-600 dark:text-dark-400">Real-time PPE compliance monitoring</p>
        </div>
        <div className={`flex items-center gap-2 px-4 py-2 rounded-lg ${
          stats.live_detection_status ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'
        }`}>
          <div className={`w-2 h-2 rounded-full ${
            stats.live_detection_status ? 'bg-green-500 animate-pulse' : 'bg-gray-400'
          }`}></div>
          <span className="font-medium">
            {stats.live_detection_status ? 'Live Detection Active' : 'Detection Inactive'}
          </span>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {statCards.map((card, index) => {
          const Icon = card.icon;
          return (
            <motion.div
              key={card.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className="glass-card p-6 hover:shadow-xl transition-shadow"
            >
              <div className="flex items-start justify-between">
                <div>
                  <p className="text-sm font-medium text-dark-600 dark:text-dark-400 mb-1">
                    {card.title}
                  </p>
                  <p className="text-3xl font-bold text-dark-900 dark:text-white">
                    {card.value}
                  </p>
                  <p className="text-sm text-green-600 dark:text-green-400 mt-2">
                    {card.change} from last week
                  </p>
                </div>
                <div className={`${card.color} p-3 rounded-lg`}>
                  <Icon className="w-6 h-6 text-white" />
                </div>
              </div>
            </motion.div>
          );
        })}
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.6 }}
        className="glass-card p-6"
      >
        <h3 className="text-xl font-bold text-dark-900 dark:text-white mb-4">Recent Activity</h3>
        <div className="space-y-4">
          {[1, 2, 3].map((i) => (
            <div key={i} className="flex items-center gap-4 p-4 bg-dark-50 dark:bg-dark-700/50 rounded-lg">
              <div className="w-10 h-10 bg-primary-600 rounded-full flex items-center justify-center">
                <ShieldCheck className="w-5 h-5 text-white" />
              </div>
              <div className="flex-1">
                <p className="font-medium text-dark-900 dark:text-white">
                  Detection #{1000 + i} completed
                </p>
                <p className="text-sm text-dark-600 dark:text-dark-400">
                  {i} hours ago • 5 workers detected
                </p>
              </div>
              <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-medium">
                Safe
              </span>
            </div>
          ))}
        </div>
      </motion.div>
    </div>
  );
};

export default Dashboard;
