import React, { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'
import QuestCard from './components/QuestCard'
import UserStats from './components/UserStats'
import Leaderboard from './components/Leaderboard'
import Navigation from './components/Navigation'

const API_BASE = 'http://localhost:5000/api'

export default function App() {
  const [userId, setUserId] = useState(null)
  const [quest, setQuest] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [user, setUser] = useState(null)
  const [currentView, setCurrentView] = useState('quest') // quest, stats, leaderboard
  const [username, setUsername] = useState('')

  // Initialize or get user
  useEffect(() => {
    const initializeUser = async () => {
      const storedUserId = localStorage.getItem('userId')
      
      if (storedUserId) {
        setUserId(storedUserId)
        await fetchUser(storedUserId)
        await fetchDailyQuest(storedUserId)
      } else {
        setLoading(false)
      }
    }

    initializeUser()
  }, [])

  const createUser = async (name) => {
    try {
      setLoading(true)
      const response = await axios.post(`${API_BASE}/user`, {
        username: name || 'Adventurer',
        telegram_id: `user_${Date.now()}`
      })
      
      const newUserId = response.data.id
      localStorage.setItem('userId', newUserId)
      setUserId(newUserId)
      setUsername('')
      
      await fetchUser(newUserId)
      await fetchDailyQuest(newUserId)
      setCurrentView('quest')
    } catch (err) {
      setError('Failed to create user')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const fetchUser = async (id) => {
    try {
      const response = await axios.get(`${API_BASE}/user/${id}`)
      setUser(response.data)
    } catch (err) {
      console.error('Failed to fetch user:', err)
    }
  }

  const fetchDailyQuest = async (id) => {
    try {
      setLoading(true)
      const response = await axios.get(`${API_BASE}/daily-quest/${id}`)
      setQuest(response.data)
      setError(null)
    } catch (err) {
      setError('Failed to load quest')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const completeQuest = async () => {
    if (!quest || !userId) return
    
    try {
      setLoading(true)
      const response = await axios.post(
        `${API_BASE}/quest/${quest.id}/complete/${userId}`
      )
      
      await fetchUser(userId)
      
      // Show completion message
      alert(`🎉 Quest Completed! +${response.data.xp_earned} XP\nStreak: ${response.data.streak}`)
      
      // Refresh quest
      await fetchDailyQuest(userId)
    } catch (err) {
      if (err.response?.status === 400) {
        alert('Already completed today!')
      } else {
        setError('Failed to complete quest')
      }
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  if (!userId) {
    return (
      <div className="app-container">
        <div className="login-container">
          <div className="login-card">
            <h1>🎮 SideQuest</h1>
            <p>Daily Random Adventures</p>
            
            <div className="login-form">
              <input
                type="text"
                placeholder="Enter your name"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && createUser(username)}
              />
              <button 
                onClick={() => createUser(username)}
                className="btn-primary"
              >
                Start Adventure
              </button>
              <button 
                onClick={() => createUser('Adventurer')}
                className="btn-secondary"
              >
                Skip
              </button>
            </div>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="app-container">
      <Navigation 
        currentView={currentView} 
        setCurrentView={setCurrentView}
        user={user}
      />
      
      <div className="container">
        {currentView === 'quest' && (
          <div className="quest-view">
            <QuestCard 
              quest={quest} 
              loading={loading}
              error={error}
              onComplete={completeQuest}
              user={user}
            />
          </div>
        )}
        
        {currentView === 'stats' && user && (
          <UserStats userId={userId} />
        )}
        
        {currentView === 'leaderboard' && (
          <Leaderboard />
        )}
      </div>
    </div>
  )
}
