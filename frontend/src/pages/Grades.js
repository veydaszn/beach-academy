import React, { useState } from 'react';
import { Search, Plus } from 'lucide-react';

export default function Grades() {
  const [searchTerm, setSearchTerm] = useState('');

  const gradeData = [
    { id: 1, student: 'John Doe', subject: 'Mathematics', marks: 85, grade: 'A' },
    { id: 2, student: 'Jane Smith', subject: 'English', marks: 92, grade: 'A' },
    { id: 3, student: 'Bob Johnson', subject: 'Science', marks: 78, grade: 'B' },
    { id: 4, student: 'Alice Brown', subject: 'Mathematics', marks: 65, grade: 'D' },
    { id: 5, student: 'Charlie Wilson', subject: 'History', marks: 88, grade: 'A' },
  ];

  const filteredGrades = gradeData.filter((grade) =>
    grade.student.toLowerCase().includes(searchTerm.toLowerCase()) ||
    grade.subject.includes(searchTerm)
  );

  const getGradeColor = (grade) => {
    switch (grade) {
      case 'A':
        return 'bg-green-100 text-green-800';
      case 'B':
        return 'bg-blue-100 text-blue-800';
      case 'C':
        return 'bg-yellow-100 text-yellow-800';
      case 'D':
        return 'bg-orange-100 text-orange-800';
      case 'F':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="p-8 bg-light min-h-screen">
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-4xl font-bold text-dark">Grades</h1>
        <button className="px-6 py-3 bg-primary text-white rounded-lg hover:bg-blue-700 transition flex items-center gap-2">
          <Plus size={20} /> Add Grade
        </button>
      </div>

      <div className="mb-6 relative">
        <Search size={20} className="absolute left-3 top-3 text-gray-400" />
        <input
          type="text"
          placeholder="Search grades..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
        />
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-50 border-b border-gray-200">
            <tr>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Student</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Subject</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Marks</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Grade</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Action</th>
            </tr>
          </thead>
          <tbody>
            {filteredGrades.length > 0 ? (
              filteredGrades.map((grade) => (
                <tr key={grade.id} className="border-b border-gray-200 hover:bg-gray-50 transition">
                  <td className="px-6 py-4 text-sm text-dark font-medium">{grade.student}</td>
                  <td className="px-6 py-4 text-sm text-gray-600">{grade.subject}</td>
                  <td className="px-6 py-4 text-sm text-dark font-semibold">{grade.marks}/100</td>
                  <td className="px-6 py-4">
                    <span className={`px-3 py-1 rounded-full text-sm font-semibold ${getGradeColor(grade.grade)}`}>
                      {grade.grade}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <button className="text-primary text-sm hover:underline">Edit</button>
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="5" className="px-6 py-8 text-center text-gray-600">
                  No grades found
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
