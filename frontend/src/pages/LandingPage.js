import React from 'react';
import { Link } from 'react-router-dom';
import { ArrowRight, BookOpen, Users, BarChart3, Shield } from 'lucide-react';

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-cyan-50">
      {/* Navigation */}
      <nav className="bg-white shadow-sm">
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold text-primary">🏫 Beach Academy</h1>
          <div className="flex gap-4">
            <Link to="/login" className="px-4 py-2 text-gray-700 hover:text-primary transition">
              Login
            </Link>
            <button className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-blue-700 transition">
              Sign Up
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-6xl mx-auto px-6 py-20">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          <div>
            <h2 className="text-5xl font-bold text-dark mb-6 leading-tight">
              Manage Your School <span className="text-primary">Efficiently</span>
            </h2>
            <p className="text-lg text-gray-600 mb-8 leading-relaxed">
              Beach Academy is a comprehensive management system designed for modern schools. 
              Streamline student records, attendance, grades, and communications all in one place.
            </p>
            <div className="flex gap-4">
              <Link
                to="/login"
                className="px-6 py-3 bg-primary text-white rounded-lg hover:bg-blue-700 transition flex items-center gap-2"
              >
                Get Started <ArrowRight size={20} />
              </Link>
              <button className="px-6 py-3 border-2 border-primary text-primary rounded-lg hover:bg-blue-50 transition">
                Learn More
              </button>
            </div>
          </div>
          <div className="bg-gradient-to-br from-primary to-secondary rounded-2xl p-8 text-white shadow-xl">
            <div className="space-y-4">
              <div className="bg-white/20 rounded-lg p-4 backdrop-blur-sm">
                <h3 className="font-semibold mb-2">📊 Real-time Analytics</h3>
                <p className="text-sm text-blue-100">Track performance metrics instantly</p>
              </div>
              <div className="bg-white/20 rounded-lg p-4 backdrop-blur-sm">
                <h3 className="font-semibold mb-2">👥 Student Management</h3>
                <p className="text-sm text-blue-100">Complete enrollment and profiles</p>
              </div>
              <div className="bg-white/20 rounded-lg p-4 backdrop-blur-sm">
                <h3 className="font-semibold mb-2">📝 Attendance System</h3>
                <p className="text-sm text-blue-100">Automated tracking and reporting</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="bg-white py-20 mt-20">
        <div className="max-w-6xl mx-auto px-6">
          <h3 className="text-4xl font-bold text-center mb-16 text-dark">
            Powerful Features
          </h3>
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
            {[
              { icon: BookOpen, title: 'Student Records', desc: 'Complete student profiles and history' },
              { icon: Users, title: 'Teacher Management', desc: 'Manage staff and assignments' },
              { icon: BarChart3, title: 'Grades & Analytics', desc: 'Track academic performance' },
              { icon: Shield, title: 'Role-based Access', desc: 'Secure permission system' },
            ].map((feature, i) => (
              <div key={i} className="bg-gray-50 rounded-xl p-6 hover:shadow-lg transition">
                <feature.icon size={32} className="text-primary mb-4" />
                <h4 className="text-lg font-semibold mb-2 text-dark">{feature.title}</h4>
                <p className="text-gray-600 text-sm">{feature.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-gradient-to-r from-primary to-secondary py-16 mt-20">
        <div className="max-w-4xl mx-auto px-6 text-center text-white">
          <h3 className="text-4xl font-bold mb-6">Ready to Transform Your School?</h3>
          <p className="text-lg mb-8 text-blue-100">
            Join hundreds of schools using Beach Academy
          </p>
          <Link
            to="/login"
            className="inline-block px-8 py-4 bg-white text-primary rounded-lg font-semibold hover:bg-blue-50 transition"
          >
            Start Free Trial
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-dark text-gray-400 py-8 mt-20">
        <div className="max-w-6xl mx-auto px-6 text-center">
          <p>&copy; 2024 Beach Academy. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
}
