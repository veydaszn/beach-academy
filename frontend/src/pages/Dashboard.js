import React, { useState, useEffect } from 'react';
import { BarChart3, Users, BookOpen, TrendingUp } from 'lucide-react';
import { dashboardService } from '../services/api';

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboard();
  }, []);

  const fetchDashboard = async () => {
    try {
      const response = await dashboardService.getAdminDashboard();
      setStats(response.data);
    } catch (error) {
      console.error('Failed to fetch dashboard:', error);
    } finally {
      setLoading(false);
    }
  };

  const StatCard = ({ icon: Icon, title, value, color }) => (
    <div className="bg-white rounded-lg shadow p-6 border-l-4" style={{ borderLeftColor: color }}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-gray-600 text-sm">{title}</p>
          <p className="text-3xl font-bold text-dark mt-2">{value}</p>
        </div>
        <Icon size={40} style={{ color }} className="opacity-20" />
      </div>
    </div>
  );

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
      </div>
    );
  }

  return (
    <div className="p-8 bg-light min-h-screen">
      <h1 className="text-4xl font-bold text-dark mb-8">Dashboard</h1>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <StatCard
          icon={Users}
          title="Total Students"
          value={stats?.total_students || 0}
          color="#0066cc"
        />
        <StatCard
          icon={BookOpen}
          title="Total Teachers"
          value={stats?.total_teachers || 0}
          color="#00a8e8"
        />
        <StatCard
          icon={Users}
          title="Total Parents"
          value={stats?.total_parents || 0}
          color="#10b981"
        />
        <StatCard
          icon={TrendingUp}
          title="Active Users"
          value={stats?.active_users || 0}
          color="#f59e0b"
        />
      </div>

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Attendance */}
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-xl font-bold text-dark mb-4">Attendance Overview</h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-gray-600">Present</span>
                <span className="font-bold text-dark">{stats?.attendance?.present || 0}</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div
                  className="bg-success h-2 rounded-full"
                  style={{
                    width: `${stats?.attendance?.percentage || 0}%`,
                  }}
                ></div>
              </div>
            </div>
            <p className="text-sm text-gray-600">
              {stats?.attendance?.percentage?.toFixed(1) || 0}% attendance rate
            </p>
          </div>
        </div>

        {/* Fees */}
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-xl font-bold text-dark mb-4">Fees Status</h3>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Collected</span>
              <span className="font-bold text-success">${stats?.fees?.collected || 0}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Outstanding</span>
              <span className="font-bold text-danger">${stats?.fees?.outstanding || 0}</span>
            </div>
            <div className="pt-2 border-t">
              <p className="text-sm text-gray-600">
                {stats?.fees?.percentage?.toFixed(1) || 0}% collected
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Recent Announcements */}
      <div className="bg-white rounded-lg shadow p-6 mt-6">
        <h3 className="text-xl font-bold text-dark mb-4">Recent Announcements</h3>
        <div className="space-y-3">
          {stats?.recent_announcements?.slice(0, 3).map((announcement, i) => (
            <div key={i} className="p-3 bg-blue-50 rounded-lg border-l-4 border-primary">
              <p className="font-semibold text-dark text-sm">{announcement.title}</p>
              <p className="text-gray-600 text-xs mt-1">{announcement.content}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
