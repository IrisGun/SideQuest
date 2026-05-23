from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, time
import logging
import os
from dotenv import load_dotenv

from app import app, db
from models import User, Quest, QuestCompletion
from notifications import NotificationService
from datetime import date as dateobject
import random

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()


def send_daily_quests():
    """Send daily quest notification to all users"""
    with app.app_context():
        logger.info("Starting daily quest distribution...")

        users = User.query.all()

        for user in users:
            try:
                # Get a random quest
                quest = Quest.query.order_by(db.func.random()).first()

                if quest:
                    quest_dict = {
                        'id': quest.id,
                        'title': quest.title,
                        'description': quest.description,
                        'difficulty': quest.difficulty,
                        'xp': quest.xp,
                        'category': quest.category
                    }

                    # Send via Telegram if user has ID
                    if user.telegram_id:
                        NotificationService.send_notification(user, quest_dict, 'telegram')

                    # Send via Email if user has email
                    if user.email:
                        NotificationService.send_notification(user, quest_dict, 'email')

            except Exception as e:
                logger.error(f"Failed to send quest to user {user.id}: {e}")

        logger.info("Daily quest distribution completed")


def start_scheduler():
    """Start the background scheduler"""
    if not scheduler.running:
        # Schedule daily quest at 9 AM
        scheduler.add_job(
            send_daily_quests,
            'cron',
            hour=9,
            minute=0,
            id='daily_quest',
            name='Send daily quest',
            replace_existing=True
        )

        scheduler.start()
        logger.info("Scheduler started. Daily quests at 9:00 AM")


def stop_scheduler():
    """Stop the background scheduler"""
    if scheduler.running:
        scheduler.shutdown()
        logger.info("Scheduler stopped")


if __name__ == '__main__':
    start_scheduler()

    try:
        # Keep the scheduler running
        import time
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        stop_scheduler()
