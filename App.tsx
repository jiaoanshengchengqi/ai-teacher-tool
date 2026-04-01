import React from 'react';
import { Routes, Route } from 'react-router-dom';
import { Layout } from 'antd';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import LessonGenerator from './pages/LessonGenerator';
import LessonList from './pages/LessonList';
import TemplateList from './pages/TemplateList';
import Profile from './pages/Profile';
import Subscription from './pages/Subscription';
import ProtectedRoute from './components/ProtectedRoute';
import LayoutComponent from './components/Layout';

const { Content } = Layout;

function App() {
  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/" element={
          <ProtectedRoute>
            <LayoutComponent>
              <Content style={{ padding: '24px' }}>
                <Dashboard />
              </Content>
            </LayoutComponent>
          </ProtectedRoute>
        }>
          <Route index element={<Dashboard />} />
          <Route path="lessons/generate" element={
            <ProtectedRoute>
              <LayoutComponent>
                <Content style={{ padding: '24px' }}>
                  <LessonGenerator />
                </Content>
              </LayoutComponent>
            </ProtectedRoute>
          } />
          <Route path="lessons" element={
            <ProtectedRoute>
              <LayoutComponent>
                <Content style={{ padding: '24px' }}>
                  <LessonList />
                </Content>
              </LayoutComponent>
            </ProtectedRoute>
          } />
          <Route path="templates" element={
            <ProtectedRoute>
              <LayoutComponent>
                <Content style={{ padding: '24px' }}>
                  <TemplateList />
                </Content>
              </LayoutComponent>
            </ProtectedRoute>
          } />
          <Route path="profile" element={
            <ProtectedRoute>
              <LayoutComponent>
                <Content style={{ padding: '24px' }}>
                  <Profile />
                </Content>
              </LayoutComponent>
            </ProtectedRoute>
          } />
          <Route path="subscription" element={
            <ProtectedRoute>
              <LayoutComponent>
                <Content style={{ padding: '24px' }}>
                  <Subscription />
                </Content>
              </LayoutComponent>
            </ProtectedRoute>
          } />
        </Route>
      </Routes>
    </Layout>
  );
}

export default App;