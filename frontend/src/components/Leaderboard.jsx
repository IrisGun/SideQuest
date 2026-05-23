import React, { useState, useEffect } from 'react'
import axios from 'axios'
import './Leaderboard.css'

const API_BASE = 'http://localhost:5000/api'

const Leaderboard = () => {
  const [leaderboard, setLeaderboard] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchLeaderboard = async () => {
      try {
        const response = await axios.get(`${API_BASE}/leaderboard?limit=20`)
        setLeaderboard(response.data)
      } catch (err) {
        console.error('Failed to fetch leaderboard:', err)
      } finally {
        setLoading(false)
      }
    }

    fetchLeaderboard()
  }, [])

  if (loading) return <div className="loading">Loading leaderboard...</div>

  return (
    <div className="leaderboard-container">
      <h1>🏆 Leaderboard</h1>

      <div className="leaderboard-table">
        <div className="table-header">
          <div className="rank">Rank</div>
          <div className="name">Name</div>
          <div className="level">Level</div>
          <div className="xp">XP</div>
          <div className="streak">Streak</div>
        </div>

        {leaderboard.map((player) => (
          <div key={player.rank} className={`table-row ${player.rank <= 3 ? `top-${player.rank}` : ''}`}>
            <div className="rank">
              {player.rank === 1 && '🥇'}
              {player.rank === 2 && '🥈'}
              {player.rank === 3 && '🥉'}
              {player.rank > 3 && `#${player.rank}`}
            </div>
            <div className="name">{player.username}</div>
            <div className="level">Level {player.level}</div>
            <div className="xp">{player.xp}</div>
            <div className="streak">🔥 {player.streak}</div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default Leaderboard
