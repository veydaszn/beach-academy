import React from 'react';
import { Menu, LogOut, User } from 'lucide-react';

export default function Navbar({ setSidebarOpen }) {
  return (
    <nav className="bg-white shadow-md border-b border-gray-200">
      <div className="px-6 py-4 flex items-center justify-between">
        <button
          onClick={() => setSidebarOpen(prev => !prev)}
          className="text-gray-600 hover:text-primary transition"
        >
          <Menu size={24} />
        </button>
        
        <h1 className="text-xl font-bold text-primary">Beach Academy</h1>
        
        <div className="flex items-center gap-4">
          <button className="p-2 hover:bg-gray-100 rounded-lg transition">
            <User size={20} className="text-gray-600" />
          </button>
          <button className="text-red-500 hover:bg-red-50 p-2 rounded-lg transition">
            <LogOut size={20} />
          </button>
        </div>
      </div>
    </nav>
  );
}
