from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime, date as dateobject
import json
import random
import os
from dotenv import load_dotenv

from models import db, User, Quest, QuestCompletion

load_dotenv()

app = Flask(__name__)

# Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sidequest.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

# Load quests from JSON
def load_quests_from_json():
    with open('quests.json', 'r') as f:
        return json.load(f)

# Initialize quests in database
def init_quests():
    if Quest.query.first() is None:
        quests_data = load_quests_from_json()
        for quest_data in quests_data:
            quest = Quest(
                title=quest_data['title'],
                description=quest_data['description'],
                difficulty=quest_data['difficulty'],
                xp=quest_data['xp'],
                category=quest_data['category']
            )
            db.session.add(quest)
        db.session.commit()

@app.before_request
def before_first_request():
    with app.app_context():
        db.create_all()
        init_quests()

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': str(error)}), 400

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# Routes

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200

@app.route('/api/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify({
        'id': user.id,
        'username': user.username,
        'xp': user.xp,
        'level': user.level,
        'streak': user.streak,
        'last_quest_date': user.last_quest_date.isoformat() if user.last_quest_date else None
    }), 200

@app.route('/api/user', methods=['POST'])
def create_user():
    data = request.get_json()
    
    # Check if user already exists
    if data.get('telegram_id'):
        existing = User.query.filter_by(telegram_id=data['telegram_id']).first()
        if existing:
            return jsonify({'id': existing.id}), 200
    
    user = User(
        telegram_id=data.get('telegram_id'),
        email=data.get('email'),
        username=data.get('username', 'Adventurer')
    )
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'id': user.id}), 201

@app.route('/api/daily-quest/<int:user_id>', methods=['GET'])
def daily_quest(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    today = dateobject.today()
    
    # Get all quests
    quests = Quest.query.all()
    
    # Check if user already got a quest today
    today_completion = QuestCompletion.query.filter_by(
        user_id=user_id,
        completed_date=today
    ).first()
    
    if today_completion:
        quest = today_completion.quest
        return jsonify({
            'id': quest.id,
            'title': quest.title,
            'description': quest.description,
            'difficulty': quest.difficulty,
            'xp': quest.xp,
            'category': quest.category,
            'completed': True
        }), 200
    
    # Select random quest
    quest = random.choice(quests)
    
    return jsonify({
        'id': quest.id,
        'title': quest.title,
        'description': quest.description,
        'difficulty': quest.difficulty,
        'xp': quest.xp,
        'category': quest.category,
        'completed': False
    }), 200

@app.route('/api/quest/<int:quest_id>/complete/<int:user_id>', methods=['POST'])
def complete_quest(quest_id, user_id):
    user = User.query.get(user_id)
    quest = Quest.query.get(quest_id)
    
    if not user or not quest:
        return jsonify({'error': 'User or quest not found'}), 404
    
    today = dateobject.today()
    
    # Check if already completed today
    existing = QuestCompletion.query.filter_by(
        user_id=user_id,
        quest_id=quest_id,
        completed_date=today
    ).first()
    
    if existing:
        return jsonify({'error': 'Quest already completed today'}), 400
    
    # Update user XP
    user.xp += quest.xp
    
    # Calculate level (every 100 XP = 1 level)
    user.level = (user.xp // 100) + 1
    
    # Update streak
    yesterday = dateobject.fromordinal(today.toordinal() - 1)
    yesterday_completion = QuestCompletion.query.filter_by(
        user_id=user_id,
        completed_date=yesterday
    ).first()
    
    if yesterday_completion:
        user.streak += 1
    else:
        user.streak = 1
    
    user.last_quest_date = today
    
    # Record completion
    completion = QuestCompletion(
        user_id=user_id,
        quest_id=quest_id,
        xp_earned=quest.xp
    )
    
    db.session.add(completion)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'xp_earned': quest.xp,
        'total_xp': user.xp,
        'level': user.level,
        'streak': user.streak
    }), 200

@app.route('/api/leaderboard', methods=['GET'])
def leaderboard():
    limit = request.args.get('limit', 10, type=int)
    users = User.query.order_by(User.xp.desc()).limit(limit).all()
    
    leaderboard_data = [
        {
            'rank': i + 1,
            'username': user.username,
            'xp': user.xp,
            'level': user.level,
            'streak': user.streak
        }
        for i, user in enumerate(users)
    ]
    
    return jsonify(leaderboard_data), 200

@app.route('/api/stats/<int:user_id>', methods=['GET'])
def user_stats(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    total_completions = QuestCompletion.query.filter_by(user_id=user_id).count()
    
    # Get completion by category
    category_stats = db.session.query(
        Quest.category,
        db.func.count(QuestCompletion.id).label('count')
    ).join(QuestCompletion).filter(
        QuestCompletion.user_id == user_id
    ).group_by(Quest.category).all()
    
    return jsonify({
        'username': user.username,
        'xp': user.xp,
        'level': user.level,
        'streak': user.streak,
        'total_completions': total_completions,
        'categories': [
            {'category': cat[0], 'completed': cat[1]}
            for cat in category_stats
        ]
    }), 200

@app.route('/api/quests', methods=['GET'])
def get_all_quests():
    quests = Quest.query.all()
    return jsonify([
        {
            'id': q.id,
            'title': q.title,
            'description': q.description,
            'difficulty': q.difficulty,
            'xp': q.xp,
            'category': q.category
        }
        for q in quests
    ]), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
