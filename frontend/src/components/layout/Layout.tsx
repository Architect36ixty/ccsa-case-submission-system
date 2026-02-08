import React from 'react';
import { Outlet, Link } from 'react-router-dom';
import { Scale, Menu, X } from 'lucide-react';

const Layout: React.FC = () => {
  const [isMenuOpen, setIsMenuOpen] = React.useState(false);

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-primary-800 text-white shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-3">
              <Scale className="h-8 w-8" />
              <span className="text-xl font-bold">CCSA Case Portal</span>
            </div>
            
            <div className="hidden md:flex items-center space-x-4">
              <Link to="/" className="px-3 py-2 rounded-md hover:bg-primary-700 transition">
                Home
              </Link>
              <Link to="/submit-case" className="px-3 py-2 rounded-md hover:bg-primary-700 transition">
                Submit Case
              </Link>
              <Link to="/track-case" className="px-3 py-2 rounded-md hover:bg-primary-700 transition">
                Track Case
              </Link>
              <Link to="/login" className="px-3 py-2 bg-white text-primary-800 rounded-md hover:bg-gray-100 transition">
                Login
              </Link>
            </div>

            <div className="md:hidden">
              <button
                onClick={() => setIsMenuOpen(!isMenuOpen)}
                className="p-2 rounded-md hover:bg-primary-700"
              >
                {isMenuOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
              </button>
            </div>
          </div>
        </div>

        {isMenuOpen && (
          <div className="md:hidden">
            <div className="px-2 pt-2 pb-3 space-y-1">
              <Link to="/" className="block px-3 py-2 rounded-md hover:bg-primary-700">
                Home
              </Link>
              <Link to="/submit-case" className="block px-3 py-2 rounded-md hover:bg-primary-700">
                Submit Case
              </Link>
              <Link to="/track-case" className="block px-3 py-2 rounded-md hover:bg-primary-700">
                Track Case
              </Link>
              <Link to="/login" className="block px-3 py-2 rounded-md hover:bg-primary-700">
                Login
              </Link>
            </div>
          </div>
        )}
      </nav>

      <main className="flex-grow">
        <Outlet />
      </main>

      <footer className="bg-gray-800 text-white">
        <div className="max-w-7xl mx-auto py-8 px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <h3 className="text-lg font-semibold mb-4">CCSA Portal</h3>
              <p className="text-gray-400 text-sm">
                Digital case submission system for the Competition Commission South Africa.
              </p>
            </div>
            <div>
              <h3 className="text-lg font-semibold mb-4">Quick Links</h3>
              <ul className="space-y-2 text-sm">
                <li><Link to="/" className="text-gray-400 hover:text-white">Home</Link></li>
                <li><Link to="/submit-case" className="text-gray-400 hover:text-white">Submit Case</Link></li>
                <li><Link to="/track-case" className="text-gray-400 hover:text-white">Track Case</Link></li>
              </ul>
            </div>
            <div>
              <h3 className="text-lg font-semibold mb-4">Contact</h3>
              <p className="text-gray-400 text-sm">
                For support, please contact the CCSA IT department.
              </p>
            </div>
          </div>
          <div className="mt-8 pt-8 border-t border-gray-700 text-center text-sm text-gray-400">
            © 2024 Competition Commission South Africa. All rights reserved.
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Layout;
