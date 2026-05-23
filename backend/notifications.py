import os
from datetime import datetime
import logging
from dotenv import load_dotenv

# Telegram imports (optional)
try:
    from telegram import Bot
    from telegram.error import TelegramError
    TELEGRAM_AVAILABLE = True
except ImportError:
    TELEGRAM_AVAILABLE = False

# Email imports (optional)
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NotificationService:
    """Service for sending notifications via Telegram and/or Email"""

    @staticmethod
    def send_telegram_quest(user_telegram_id, quest):
        """Send quest notification via Telegram"""
        if not TELEGRAM_AVAILABLE:
            logger.warning("Telegram not available. Install python-telegram-bot.")
            return False

        try:
            bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
            if not bot_token:
                logger.warning("TELEGRAM_BOT_TOKEN not set")
                return False

            bot = Bot(token=bot_token)

            message = f"""
🎮 **Today's Side Quest**

**{quest['title']}**

{quest['description']}

📊 Difficulty: {quest['difficulty'].upper()}
💰 Reward: +{quest['xp']} XP
🏷️ Category: {quest['category']}

Good luck, adventurer! 🚀
"""

            bot.send_message(
                chat_id=user_telegram_id,
                text=message,
                parse_mode='Markdown'
            )
            logger.info(f"Telegram notification sent to {user_telegram_id}")
            return True

        except TelegramError as e:
            logger.error(f"Telegram error: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return False

    @staticmethod
    def send_email_quest(email, quest):
        """Send quest notification via Email"""
        try:
            smtp_server = os.getenv('SMTP_SERVER')
            smtp_port = int(os.getenv('SMTP_PORT', 587))
            sender_email = os.getenv('SENDER_EMAIL')
            sender_password = os.getenv('SENDER_PASSWORD')

            if not all([smtp_server, sender_email, sender_password]):
                logger.warning("Email configuration incomplete")
                return False

            message = MIMEMultipart('alternative')
            message['Subject'] = f"🎮 {quest['title']} - Your Daily Quest"
            message['From'] = sender_email
            message['To'] = email

            # Plain text version
            text = f"""
Today's Side Quest

{quest['title']}

{quest['description']}

Difficulty: {quest['difficulty'].upper()}
Reward: +{quest['xp']} XP
Category: {quest['category']}

Good luck, adventurer!
"""

            # HTML version
            html = f"""
<html>
  <body>
    <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
      <h2>🎮 Today's Side Quest</h2>
      <h3>{quest['title']}</h3>
      <p>{quest['description']}</p>
      
      <div style="background: #f0f0f0; padding: 15px; border-radius: 8px; margin: 20px 0;">
        <p><strong>Difficulty:</strong> {quest['difficulty'].upper()}</p>
        <p><strong>Reward:</strong> +{quest['xp']} XP</p>
        <p><strong>Category:</strong> {quest['category']}</p>
      </div>
      
      <p>Good luck, adventurer! 🚀</p>
    </div>
  </body>
</html>
"""

            part1 = MIMEText(text, 'plain')
            part2 = MIMEText(html, 'html')
            message.attach(part1)
            message.attach(part2)

            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(sender_email, sender_password)
                server.send_message(message)

            logger.info(f"Email notification sent to {email}")
            return True

        except Exception as e:
            logger.error(f"Email error: {e}")
            return False

    @staticmethod
    def send_notification(user, quest, method='telegram'):
        """Send notification using specified method"""
        if method == 'telegram' and user.telegram_id:
            return NotificationService.send_telegram_quest(user.telegram_id, quest)
        elif method == 'email' and user.email:
            return NotificationService.send_email_quest(user.email, quest)
        else:
            logger.warning(f"Cannot send {method} notification: missing user data")
            return False


# Example usage:
if __name__ == '__main__':
    # Example quest
    example_quest = {
        'title': 'NPC Energy',
        'description': 'Go somewhere without using your phone for 30 minutes.',
        'difficulty': 'easy',
        'xp': 10,
        'category': 'mindfulness'
    }

    # Test telegram
    # NotificationService.send_telegram_quest('YOUR_CHAT_ID', example_quest)

    # Test email
    # NotificationService.send_email_quest('user@example.com', example_quest)
