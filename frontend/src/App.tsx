import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Layout from './components/layout/Layout';
import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import CaseSubmission from './pages/CaseSubmission';
import CaseTracking from './pages/CaseTracking';

const App: React.FC = () => {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<Home />} />
        <Route path="login" element={<Login />} />
        <Route path="register" element={<Register />} />
        <Route path="dashboard" element={<Dashboard />} />
        <Route path="submit-case" element={<CaseSubmission />} />
        <Route path="case/:id" element={<CaseTracking />} />
      </Route>
    </Routes>
  );
};

export default App;
