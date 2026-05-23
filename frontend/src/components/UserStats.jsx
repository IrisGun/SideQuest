import React, { useState, useEffect } from 'react'
import axios from 'axios'
import './UserStats.css'

const API_BASE = 'http://localhost:5000/api'

const UserStats = ({ userId }) => {
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await axios.get(`${API_BASE}/stats/${userId}`)
        setStats(response.data)
      } catch (err) {
        console.error('Failed to fetch stats:', err)
      } finally {
        setLoading(false)
      }
    }

    fetchStats()
  }, [userId])

  if (loading) return <div className="loading">Loading stats...</div>

  if (!stats) return <div className="error">Failed to load stats</div>

  return (
    <div className="stats-container">
      <h1>Your Statistics</h1>

      <div className="stats-grid">
        <div className="stat-box">
          <div className="stat-label">Total XP</div>
          <div className="stat-value">{stats.xp}</div>
        </div>

        <div className="stat-box">
          <div className="stat-label">Level</div>
          <div className="stat-value">{stats.level}</div>
        </div>

        <div className="stat-box">
          <div className="stat-label">Current Streak</div>
          <div className="stat-value">🔥 {stats.streak}</div>
        </div>

        <div className="stat-box">
          <div className="stat-label">Quests Completed</div>
          <div className="stat-value">{stats.total_completions}</div>
        </div>
      </div>

      {stats.categories && stats.categories.length > 0 && (
        <div className="categories-section">
          <h2>Completed by Category</h2>
          <div className="categories-grid">
            {stats.categories.map((cat, idx) => (
              <div key={idx} className="category-item">
                <span className="category-name">
                  {cat.category.charAt(0).toUpperCase() + cat.category.slice(1)}
                </span>
                <span className="category-count">{cat.completed}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default UserStats
