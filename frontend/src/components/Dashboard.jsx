import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import StateCard from './Statecard'

const Dashboard = () => {
  const [states, setStates] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const navigate = useNavigate()
  
  const user = JSON.parse(localStorage.getItem('user') || '{}')

  useEffect(() => {
    fetchStates()
  }, [])

  const fetchStates = async () => {
    try {
      const response = await fetch('/api/states')
      if (response.ok) {
        const data = await response.json()
        setStates(data)
      } else {
        setError('Failed to load states data')
      }
    } catch (err) {
      setError('Network error. Please check your connection and ensure the backend is running.')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('user')
    navigate('/login')
  }

  const regions = [...new Set(states.map(state => state.region))].sort()

  const getStatesByRegion = (region) => {
    return states.filter(state => state.region === region)
  }

  if (loading) {
    return (
      <div className="container">
        <div className="text-center">
          <h2>Loading states data...</h2>
        </div>
      </div>
    )
  }

  return (
    <div>
      <header className="header">
        <div className="navbar">
          <div className="logo">Nigerian States Explorer Application</div>
          <div className="user-info">
            <span className="user-name">Welcome, {user.full_name}</span>
            <button className="btn btn-danger" onClick={handleLogout}>
              Logout
            </button>
          </div>
        </div>
      </header>

      <div className="container">
        {error && <div className="error-message">{error}</div>}
        
        <div className="dashboard-header">
          <h1 className="dashboard-title">Dashboard</h1>
          <div className="total-states">
            <span className="btn btn-secondary">
              Total States: {states.length}
            </span>
          </div>
        </div>


        <div className="states-grid">
          {states.map(state => (
            <StateCard key={state.id} state={state} />
          ))}
        </div>
      </div>
    </div>
  )
}

export default Dashboard;