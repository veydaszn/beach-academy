import React, { useState } from 'react';
import { Calendar, Plus } from 'lucide-react';

export default function Attendance() {
  const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);

  return (
    <div className="p-8 bg-light min-h-screen">
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-4xl font-bold text-dark">Attendance</h1>
        <button className="px-6 py-3 bg-primary text-white rounded-lg hover:bg-blue-700 transition flex items-center gap-2">
          <Plus size={20} /> Mark Attendance
        </button>
      </div>

      <div className="bg-white rounded-lg shadow p-6 mb-6">
        <div className="flex items-center gap-4 mb-6">
          <Calendar size={24} className="text-primary" />
          <input
            type="date"
            value={selectedDate}
            onChange={(e) => setSelectedDate(e.target.value)}
            className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
          />
        </div>

        <table className="w-full">
          <thead className="bg-gray-50 border-b border-gray-200">
            <tr>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Student</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Enrollment #</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Status</th>
              <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Remarks</th>
            </tr>
          </thead>
          <tbody>
            {[1, 2, 3, 4, 5].map((i) => (
              <tr key={i} className="border-b border-gray-200 hover:bg-gray-50">
                <td className="px-6 py-4 text-sm text-dark font-medium">Student {i}</td>
                <td className="px-6 py-4 text-sm text-gray-600">STD-00{i}</td>
                <td className="px-6 py-4">
                  <select className="text-sm border border-gray-300 rounded px-2 py-1">
                    <option value="present">Present</option>
                    <option value="absent">Absent</option>
                    <option value="late">Late</option>
                    <option value="excused">Excused</option>
                  </select>
                </td>
                <td className="px-6 py-4">
                  <input
                    type="text"
                    placeholder="Add remarks"
                    className="text-sm border border-gray-300 rounded px-2 py-1 w-full"
                  />
                </td>
              </tr>
            ))}
          </tbody>
        </table>

        <button className="mt-6 w-full px-6 py-3 bg-success text-white rounded-lg hover:bg-green-600 transition font-semibold">
          Save Attendance
        </button>
      </div>
    </div>
  );
}
