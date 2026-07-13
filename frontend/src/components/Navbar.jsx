import { motion } from 'framer-motion';
import { Bell, Menu, User } from 'lucide-react';

const Navbar = ({ sidebarOpen, setSidebarOpen, darkMode, setDarkMode }) => {
  return (
    <motion.nav
      initial={{ y: -20, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      className="glass-card border-b border-white/20 dark:border-dark-700/20 px-6 py-4 mb-6"
    >
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="p-2 rounded-lg hover:bg-dark-100 dark:hover:bg-dark-700 transition-colors lg:hidden"
          >
            <Menu className="w-5 h-5" />
          </button>
          <div>
            <h1 className="text-2xl font-bold text-dark-900 dark:text-white">
              SafeVision AI
            </h1>
            <p className="text-sm text-dark-600 dark:text-dark-400">
              PPE Compliance Monitoring System
            </p>
          </div>
        </div>

        <div className="flex items-center gap-4">
          <button className="p-2 rounded-lg hover:bg-dark-100 dark:hover:bg-dark-700 transition-colors relative">
            <Bell className="w-5 h-5 text-dark-600 dark:text-dark-300" />
            <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
          </button>
          <div className="flex items-center gap-3 pl-4 border-l border-dark-200 dark:border-dark-700">
            <div className="w-10 h-10 bg-primary-600 rounded-full flex items-center justify-center">
              <User className="w-5 h-5 text-white" />
            </div>
            <div className="hidden sm:block">
              <p className="font-medium text-dark-900 dark:text-white">Admin</p>
              <p className="text-xs text-dark-600 dark:text-dark-400">System Administrator</p>
            </div>
          </div>
        </div>
      </div>
    </motion.nav>
  );
};

export default Navbar;
