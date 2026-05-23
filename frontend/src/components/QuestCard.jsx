import React from 'react'
import './QuestCard.css'

const QuestCard = ({ quest, loading, error, onComplete, user }) => {
  if (loading) {
    return <div className="loading">Loading quest...</div>
  }

  if (error) {
    return <div className="error">{error}</div>
  }

  if (!quest) {
    return <div className="loading">No quest available</div>
  }

  const getDifficultyColor = (difficulty) => {
    switch (difficulty?.toLowerCase()) {
      case 'easy': return '#4caf50'
      case 'medium': return '#ff9800'
      case 'hard': return '#f44336'
      default: return '#999'
    }
  }

  const getCategoryEmoji = (category) => {
    const emojis = {
      'social': '👥',
      'creative': '🎨',
      'chaotic': '🎲',
      'cozy': '☕',
      'fitness': '💪',
      'mystery': '🔍',
      'mindfulness': '🧘'
    }
    return emojis[category?.toLowerCase()] || '✨'
  }

  return (
    <div className="quest-card">
      <div className="quest-header">
        <span className="quest-category">
          {getCategoryEmoji(quest.category)} {quest.category?.charAt(0).toUpperCase() + quest.category?.slice(1)}
        </span>
        <span className="quest-difficulty" style={{ color: getDifficultyColor(quest.difficulty) }}>
          {quest.difficulty?.toUpperCase()}
        </span>
      </div>

      <h2 className="quest-title">{quest.title}</h2>
      
      <p className="quest-description">{quest.description}</p>

      <div className="quest-reward">
        <span>+{quest.xp} XP</span>
      </div>

      {quest.completed && (
        <div className="completed-badge">✓ Completed Today</div>
      )}

      {!quest.completed && (
        <button 
          className="btn-complete"
          onClick={onComplete}
        >
          Mark as Complete
        </button>
      )}

      {user && (
        <div className="user-progress">
          <div className="progress-bar">
            <div 
              className="progress-fill"
              style={{ width: `${(user.xp % 100)}%` }}
            ></div>
          </div>
          <small>{user.xp % 100} / 100 XP to next level</small>
        </div>
      )}
    </div>
  )
}

export default QuestCard
