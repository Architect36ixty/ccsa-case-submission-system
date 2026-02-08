import React from 'react';
import { Scale, FileText, Clock, Shield } from 'lucide-react';
import { Link } from 'react-router-dom';

const Home: React.FC = () => {
  return (
    <div className="space-y-16">
      <section className="bg-gradient-to-br from-primary-800 to-primary-600 text-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h1 className="text-4xl md:text-6xl font-bold mb-6">
            Competition Commission South Africa
          </h1>
          <p className="text-xl md:text-2xl mb-8 text-primary-100">
            Digital Case Submission Portal
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link
              to="/submit-case"
              className="px-8 py-3 bg-white text-primary-800 rounded-lg font-semibold hover:bg-gray-100 transition"
            >
              Submit a Case
            </Link>
            <Link
              to="/track-case"
              className="px-8 py-3 border-2 border-white rounded-lg font-semibold hover:bg-white hover:text-primary-800 transition"
            >
              Track Your Case
            </Link>
          </div>
        </div>
      </section>

      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 className="text-3xl font-bold text-center mb-12">Our Services</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          <div className="bg-white p-6 rounded-lg shadow-md">
            <FileText className="h-12 w-12 text-primary-600 mb-4" />
            <h3 className="text-xl font-semibold mb-2">Case Submission</h3>
            <p className="text-gray-600">
              Submit complaints and case-related documents securely online.
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <Clock className="h-12 w-12 text-primary-600 mb-4" />
            <h3 className="text-xl font-semibold mb-2">Real-time Tracking</h3>
            <p className="text-gray-600">
              Monitor your case status and receive updates in real-time.
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <Shield className="h-12 w-12 text-primary-600 mb-4" />
            <h3 className="text-xl font-semibold mb-2">Secure & Confidential</h3>
            <p className="text-gray-600">
              Your information is protected with enterprise-grade security.
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <Scale className="h-12 w-12 text-primary-600 mb-4" />
            <h3 className="text-xl font-semibold mb-2">Fair Process</h3>
            <p className="text-gray-600">
              Transparent and fair handling of all competition-related cases.
            </p>
          </div>
        </div>
      </section>

      <section className="bg-gray-100 py-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-white rounded-lg shadow-lg p-8 md:p-12">
            <h2 className="text-3xl font-bold mb-6">About CCSA</h2>
            <p className="text-gray-600 mb-4">
              The Competition Commission is a statutory body constituted in terms of the Competition Act, No 89 of 1998.
              Its purpose is to promote and maintain competition in the South African market to achieve economic efficiency.
            </p>
            <p className="text-gray-600 mb-4">
              This digital portal enables citizens, businesses, and legal professionals to submit complaints
              and case-related documents efficiently while ensuring robust security and confidentiality.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 mt-8">
              <Link
                to="/submit-case"
                className="px-6 py-3 bg-primary-600 text-white rounded-lg font-semibold hover:bg-primary-700 transition text-center"
              >
                Get Started
              </Link>
              <Link
                to="/track-case"
                className="px-6 py-3 border-2 border-primary-600 text-primary-600 rounded-lg font-semibold hover:bg-primary-50 transition text-center"
              >
                Track Existing Case
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
