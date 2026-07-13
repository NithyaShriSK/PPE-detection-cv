import { motion } from 'framer-motion';
import { Bell, Shield, Camera, Moon, Sun } from 'lucide-react';
import { useState, useEffect } from 'react';
import api from '../api/axios';

const Settings = () => {
  const [settings, setSettings] = useState({
    company_name: 'SafeVision AI',
    alarm_enabled: true,
    alarm_threshold: 70,
    save_violations: true,
    dark_mode: false,
    confidence_threshold: 0.5,
    iou_threshold: 0.45
  });
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    fetchSettings();
  }, []);

  const fetchSettings = async () => {
    try {
      const response = await api.get('/settings');
      setSettings(response.data);
    } catch (error) {
      console.error('Error fetching settings:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      await api.post('/settings', settings);
      // Show success message
    } catch (error) {
      console.error('Error saving settings:', error);
    } finally {
      setSaving(false);
    }
  };

  const handleChange = (key, value) => {
    setSettings({ ...settings, [key]: value });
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
        <h2 className="text-3xl font-bold text-dark-900 dark:text-white">Settings</h2>
        <p className="text-dark-600 dark:text-dark-400">Configure your SafeVision AI preferences</p>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* General Settings */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="glass-card p-6"
        >
          <h3 className="text-lg font-bold text-dark-900 dark:text-white mb-4 flex items-center gap-2">
            <Shield className="w-5 h-5" />
            General Settings
          </h3>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-dark-600 dark:text-dark-400 mb-2">
                Company Name
              </label>
              <input
                type="text"
                value={settings.company_name}
                onChange={(e) => handleChange('company_name', e.target.value)}
                className="w-full px-4 py-2 rounded-lg border border-dark-300 dark:border-dark-600 bg-white dark:bg-dark-800 text-dark-900 dark:text-white focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
          </div>
        </motion.div>

        {/* Detection Settings */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="glass-card p-6"
        >
          <h3 className="text-lg font-bold text-dark-900 dark:text-white mb-4 flex items-center gap-2">
            <Camera className="w-5 h-5" />
            Detection Settings
          </h3>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-dark-600 dark:text-dark-400 mb-2">
                Confidence Threshold: {settings.confidence_threshold}
              </label>
              <input
                type="range"
                min="0"
                max="1"
                step="0.05"
                value={settings.confidence_threshold}
                onChange={(e) => handleChange('confidence_threshold', parseFloat(e.target.value))}
                className="w-full"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-dark-600 dark:text-dark-400 mb-2">
                IoU Threshold: {settings.iou_threshold}
              </label>
              <input
                type="range"
                min="0"
                max="1"
                step="0.05"
                value={settings.iou_threshold}
                onChange={(e) => handleChange('iou_threshold', parseFloat(e.target.value))}
                className="w-full"
              />
            </div>
          </div>
        </motion.div>

        {/* Alert Settings */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="glass-card p-6"
        >
          <h3 className="text-lg font-bold text-dark-900 dark:text-white mb-4 flex items-center gap-2">
            <Bell className="w-5 h-5" />
            Alert Settings
          </h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="font-medium text-dark-900 dark:text-white">Enable Alarm</p>
                <p className="text-sm text-dark-600 dark:text-dark-400">
                  Play alarm when compliance drops below threshold
                </p>
              </div>
              <button
                onClick={() => handleChange('alarm_enabled', !settings.alarm_enabled)}
                className={`w-12 h-6 rounded-full transition-colors ${
                  settings.alarm_enabled ? 'bg-primary-600' : 'bg-dark-300 dark:bg-dark-600'
                }`}
              >
                <div
                  className={`w-5 h-5 bg-white rounded-full transition-transform ${
                    settings.alarm_enabled ? 'translate-x-6' : 'translate-x-0.5'
                  }`}
                ></div>
              </button>
            </div>
            <div>
              <label className="block text-sm font-medium text-dark-600 dark:text-dark-400 mb-2">
                Alarm Threshold: {settings.alarm_threshold}%
              </label>
              <input
                type="range"
                min="0"
                max="100"
                value={settings.alarm_threshold}
                onChange={(e) => handleChange('alarm_threshold', parseInt(e.target.value))}
                className="w-full"
              />
            </div>
            <div className="flex items-center justify-between">
              <div>
                <p className="font-medium text-dark-900 dark:text-white">Save Violations</p>
                <p className="text-sm text-dark-600 dark:text-dark-400">
                  Automatically save violation screenshots
                </p>
              </div>
              <button
                onClick={() => handleChange('save_violations', !settings.save_violations)}
                className={`w-12 h-6 rounded-full transition-colors ${
                  settings.save_violations ? 'bg-primary-600' : 'bg-dark-300 dark:bg-dark-600'
                }`}
              >
                <div
                  className={`w-5 h-5 bg-white rounded-full transition-transform ${
                    settings.save_violations ? 'translate-x-6' : 'translate-x-0.5'
                  }`}
                ></div>
              </button>
            </div>
          </div>
        </motion.div>

        {/* Appearance Settings */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="glass-card p-6"
        >
          <h3 className="text-lg font-bold text-dark-900 dark:text-white mb-4 flex items-center gap-2">
            {settings.dark_mode ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />}
            Appearance
          </h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="font-medium text-dark-900 dark:text-white">Dark Mode</p>
                <p className="text-sm text-dark-600 dark:text-dark-400">
                  Switch between light and dark theme
                </p>
              </div>
              <button
                onClick={() => handleChange('dark_mode', !settings.dark_mode)}
                className={`w-12 h-6 rounded-full transition-colors ${
                  settings.dark_mode ? 'bg-primary-600' : 'bg-dark-300 dark:bg-dark-600'
                }`}
              >
                <div
                  className={`w-5 h-5 bg-white rounded-full transition-transform ${
                    settings.dark_mode ? 'translate-x-6' : 'translate-x-0.5'
                  }`}
                ></div>
              </button>
            </div>
          </div>
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
        className="flex justify-end"
      >
        <button
          onClick={handleSave}
          disabled={saving}
          className="btn-primary px-8 py-3"
        >
          {saving ? 'Saving...' : 'Save Settings'}
        </button>
      </motion.div>
    </div>
  );
};

export default Settings;
