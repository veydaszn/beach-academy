import React from 'react';
import { Link } from 'react-router-dom';
import {
  LayoutDashboard,
  Users,
  BookOpen,
  Calendar,
  ClipboardList,
  BarChart3,
  MessageSquare,
  Settings,
} from 'lucide-react';

export default function Sidebar({ isOpen, setIsOpen }) {
  const menuItems = [
    { icon: LayoutDashboard, label: 'Dashboard', path: '/dashboard' },
    { icon: Users, label: 'Students', path: '/students' },
    { icon: BookOpen, label: 'Teachers', path: '/teachers' },
    { icon: Calendar, label: 'Attendance', path: '/attendance' },
    { icon: ClipboardList, label: 'Grades', path: '/grades' },
    { icon: BarChart3, label: 'Analytics', path: '/analytics' },
    { icon: MessageSquare, label: 'Messages', path: '/messages' },
    { icon: Settings, label: 'Settings', path: '/settings' },
  ];

  return (
    <aside
      className={`bg-dark text-white transition-all duration-300 ${
        isOpen ? 'w-64' : 'w-20'
      } border-r border-gray-700`}
    >
      <div className="h-16 flex items-center justify-center border-b border-gray-700">
        {isOpen && <h2 className="text-xl font-bold">BA</h2>}
        {!isOpen && <div className="text-2xl font-bold">B</div>}
      </div>

      <nav className="mt-8 space-y-2 px-3">
        {menuItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className="flex items-center gap-3 px-3 py-3 rounded-lg hover:bg-gray-700 transition text-gray-300 hover:text-white"
          >
            <item.icon size={20} />
            {isOpen && <span className="text-sm">{item.label}</span>}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
