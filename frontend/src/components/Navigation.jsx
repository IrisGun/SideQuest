import React from 'react'
import './Navigation.css'

const Navigation = ({ currentView, setCurrentView, user }) => {
  if (!user) return null

  return (
    <div className="nav-bar">
      <div className="user-info">
        <div className="stat-item">
          <span className="stat-label">Level</span>
          <span className="stat-value">{user.level}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">XP</span>
          <span className="stat-value">{user.xp}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Streak</span>
          <span className="stat-value">🔥 {user.streak}</span>
        </div>
      </div>

      <div className="nav-buttons">
        <button
          className={`nav-btn ${currentView === 'quest' ? 'active' : ''}`}
          onClick={() => setCurrentView('quest')}
        >
          Daily Quest
        </button>
        <button
          className={`nav-btn ${currentView === 'stats' ? 'active' : ''}`}
          onClick={() => setCurrentView('stats')}
        >
          Stats
        </button>
        <button
          className={`nav-btn ${currentView === 'leaderboard' ? 'active' : ''}`}
          onClick={() => setCurrentView('leaderboard')}
        >
          Leaderboard
        </button>
      </div>
    </div>
  )
}

export default Navigation
