import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import Signup from './components/signup'
import Login from './components/Login'
import Dashboard from './components/Dashboard'
import './App.css'

function App() {
  const isAuthenticated = () => {
    const user = localStorage.getItem('user')
    if (!user) return false
    
    try {
      const userData = JSON.parse(user)
      return userData && userData.id && userData.email
    } catch (error) {
      console.error('Error parsing user data:', error)
      return false
    }
  }

  return (
    <div className="App">
      <Routes>
        <Route path="/" element={<Navigate to="/signup" />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login />} />
        <Route 
          path="/dashboard" 
          element={
            isAuthenticated() ? <Dashboard /> : <Navigate to="/login" />
          } 
        />
      </Routes>
    </div>
  )
}

export default App