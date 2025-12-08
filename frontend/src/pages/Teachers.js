import React, { useState, useEffect } from 'react';
import { teacherService } from '../services/api';
import { Plus, Search } from 'lucide-react';

export default function Teachers() {
  const [teachers, setTeachers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchTeachers();
  }, []);

  const fetchTeachers = async () => {
    try {
      const response = await teacherService.getAll();
      setTeachers(response.data.results || response.data);
    } catch (error) {
      console.error('Failed to fetch teachers:', error);
    } finally {
      setLoading(false);
    }
  };

  const filteredTeachers = teachers.filter((teacher) =>
    teacher.user?.first_name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    teacher.user?.email?.includes(searchTerm)
  );

  return (
    <div className="p-8 bg-light min-h-screen">
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-4xl font-bold text-dark">Teachers</h1>
        <button className="px-6 py-3 bg-primary text-white rounded-lg hover:bg-blue-700 transition flex items-center gap-2">
          <Plus size={20} /> Add Teacher
        </button>
      </div>

      <div className="mb-6 relative">
        <Search size={20} className="absolute left-3 top-3 text-gray-400" />
        <input
          type="text"
          placeholder="Search teachers..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
        />
      </div>

      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {loading ? (
          <div className="col-span-full flex items-center justify-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
          </div>
        ) : filteredTeachers.length > 0 ? (
          filteredTeachers.map((teacher) => (
            <div key={teacher.id} className="bg-white rounded-lg shadow hover:shadow-lg transition p-6">
              <h3 className="text-lg font-semibold text-dark mb-2">
                {teacher.user?.first_name} {teacher.user?.last_name}
              </h3>
              <p className="text-sm text-gray-600 mb-4">{teacher.user?.email}</p>
              <div className="space-y-2 text-sm">
                <p><span className="text-gray-600">Employee ID:</span> {teacher.employee_id}</p>
                <p><span className="text-gray-600">Qualification:</span> {teacher.qualification}</p>
                <p><span className="text-gray-600">Experience:</span> {teacher.experience_years} years</p>
                <p><span className="text-gray-600">Specialization:</span> {teacher.specialization}</p>
              </div>
              <div className="mt-4 flex gap-2">
                <button className="flex-1 px-3 py-2 bg-primary text-white text-sm rounded hover:bg-blue-700 transition">
                  View
                </button>
                <button className="flex-1 px-3 py-2 border border-gray-300 text-dark text-sm rounded hover:bg-gray-50 transition">
                  Edit
                </button>
              </div>
            </div>
          ))
        ) : (
          <div className="col-span-full text-center py-12 text-gray-600">
            No teachers found
          </div>
        )}
      </div>
    </div>
  );
}
