import React, { useState, useEffect } from 'react';
import { studentService } from '../services/api';
import { Plus, Trash2, Edit2, Search } from 'lucide-react';

export default function Students() {
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchStudents();
  }, []);

  const fetchStudents = async () => {
    try {
      const response = await studentService.getAll();
      setStudents(response.data.results || response.data);
    } catch (error) {
      console.error('Failed to fetch students:', error);
    } finally {
      setLoading(false);
    }
  };

  const filteredStudents = students.filter((student) =>
    student.user?.first_name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    student.enrollment_number?.includes(searchTerm)
  );

  return (
    <div className="p-8 bg-light min-h-screen">
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-4xl font-bold text-dark">Students</h1>
        <button className="px-6 py-3 bg-primary text-white rounded-lg hover:bg-blue-700 transition flex items-center gap-2">
          <Plus size={20} /> Add Student
        </button>
      </div>

      {/* Search */}
      <div className="mb-6 relative">
        <Search size={20} className="absolute left-3 top-3 text-gray-400" />
        <input
          type="text"
          placeholder="Search students..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
        />
      </div>

      {/* Table */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        {loading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
          </div>
        ) : (
          <table className="w-full">
            <thead className="bg-gray-50 border-b border-gray-200">
              <tr>
                <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Name</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Enrollment #</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Class</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Email</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Actions</th>
              </tr>
            </thead>
            <tbody>
              {filteredStudents.length > 0 ? (
                filteredStudents.map((student) => (
                  <tr key={student.id} className="border-b border-gray-200 hover:bg-gray-50 transition">
                    <td className="px-6 py-4 text-sm text-dark font-medium">
                      {student.user?.first_name} {student.user?.last_name}
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-600">{student.enrollment_number}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{student.class_assigned?.name}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{student.user?.email}</td>
                    <td className="px-6 py-4 text-sm flex gap-2">
                      <button className="p-2 text-primary hover:bg-blue-50 rounded transition">
                        <Edit2 size={18} />
                      </button>
                      <button className="p-2 text-danger hover:bg-red-50 rounded transition">
                        <Trash2 size={18} />
                      </button>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="5" className="px-6 py-8 text-center text-gray-600">
                    No students found
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
