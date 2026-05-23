# SideQuest 🎮

Your everyday life suck?  
Let's sprinkle some random "side quest" every day to break routines and add spicy to your life.

---

## Features

- **Daily Random Quests**: Get a new quest every day with different categories
- **XP & Leveling System**: Earn XP for completing quests and level up (100 XP = 1 level, woot!)
- **Streak Counter**: Build streaks by completing quests daily (don't break the chain!)
- **User Stats**: Track your progress and completion history by category
- **Leaderboard**: Compete with other adventurers (erm, mostly different versions of yourself? Cuz most likely, you're an outsider, eh? 👀)
- **7 Quest Categories**: Social, Creative, Chaotic, Cozy, Fitness, Mystery, Mindfulness (gimme more ideas!)

## Tech Stack

- **Frontend**: React + Vite + CSS
- **Backend**: Flask + SQLAlchemy
- **Database**: SQLite (:D okay, it's just a nonsense app, don't judge!)
- **Notifications**: Telegram Bot + Email (optional, extensible)
- **Deployment**: Docker ready

---

## Quick Start (Pick Your Style)

### Option 1: Super Fast (Recommended)

**macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

**Windows:**
```bash
setup.bat
```

Then run in two terminals:
```bash
# Terminal 1
cd backend && source venv/bin/activate && python app.py

# Terminal 2
cd frontend && npm run dev
```

### Option 2: Manual Setup

**Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate  (respectfully)
uv install -r requirements.txt
python app.py
```

If you already have the env, just activate it:
```bash
cd backend
source venv/bin/activate
python app.py
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

### Option 3: Docker (if you fancy)

```bash
docker-compose up
```

**Access your app:**
- Frontend: http://localhost:5173
- API: http://localhost:5000/api
- Health check: http://localhost:5000/api/health

---

## API Quick Reference

### User Stuff
- `POST /api/user` - Create new user
- `GET /api/user/<id>` - Get user profile

### Quest Stuff
- `GET /api/daily-quest/<user_id>` - Get today's quest
- `POST /api/quest/<quest_id>/complete/<user_id>` - Mark quest done
- `GET /api/quests` - Get all available quests

### Stats & Flex
- `GET /api/stats/<user_id>` - Your stats
- `GET /api/leaderboard` - Who's winning? (spoiler: probably not you 😅, or probably you because you're freaking lonely)


---

## Project Structure

```
SideQuest/
├── backend/
│   ├── app.py                  # Magic happens here
│   ├── models.py               # Database stuff
│   ├── notifications.py        # Telegram/Email
│   ├── scheduler.py            # Daily quest sender
│   ├── quests.json             # 12 default quests (again, gimme more ideas)
│   ├── requirements.txt         # Python deps
│   ├── .env.example             # Config template
│   └── Dockerfile              # Docker config
├── frontend/
│   ├── src/App.jsx             # Main React app
│   ├── src/components/         # React components
│   ├── package.json            # Node deps
│   ├── vite.config.js          # Build config
│   └── Dockerfile              # Docker config
├── documents/                   # Detailed guides (not tracked)
│   ├── INSTALLATION.md         # Full setup guide
│   ├── API_DOCUMENTATION.md    # Complete API reference
│   └── CONTRIBUTING.md         # How to contribute
├── docker-compose.yml          # Docker setup
├── setup.sh & setup.bat         # Auto setup scripts
└── README.md                   # This file ✨
```

---

## Database Schema (The Boring Stuff)

### Users Table
- `id`, `telegram_id`, `email`, `username`
- `xp` (default: 0), `level` (default: 1), `streak` (default: 0)
- `last_quest_date`, `created_at`

### Quests Table
- `id`, `title`, `description`, `difficulty` (easy/medium/hard)
- `xp`, `category`

### Quest Completions Table
- `id`, `user_id` (FK), `quest_id` (FK)
- `completed_date`, `completed_at`, `xp_earned`

---

## Configuration

### Environment Variables

Create `.env` in backend directory (copy from `.env.example`):

```env
# Flask stuff
FLASK_ENV=development
FLASK_APP=app.py

# Telegram (optional but awesome)
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# Email (optional, if u want)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
```



### Telegram Bot Setup (Optional But Cool)

1. Message `@BotFather` on Telegram
2. Create a bot
3. Copy the token
4. Message `@userinfobot` to get your Chat ID
5. Add both to `.env`

Boom! You get daily quests on Telegram 


---

## Example Quests

1. **NPC Energy**: Go somewhere without using your phone for 30 minutes (10 XP)
2. **Main Character Walk**: Walk while listening to cinematic music (5 XP)
3. **Sincere Compliment Challenge**: Give someone a genuine compliment (12 XP)
4. **Movie Montage Day**: Pretend today is a movie montage (20 XP)
5. **Talk to a Stranger**: Have a genuine conversation with someone new (25 XP)
6. **Buy a Drink You've Never Tried**: Visit a café and order something new (8 XP)
7. **Mystery Meal**: Close your eyes and let someone pick what you eat (30 XP)
8. **Follow Your Gut**: When you have two options, flip a coin and follow it (25 XP)

---

## Difficulty Levels

- **Easy** (5-20 XP): Achievable for most people
- **Medium** (15-30 XP): Requires some effort
- **Hard** (25-50 XP): Challenging or time-consuming

---

## Quest Categories

- 🧘 **Mindfulness**: Zen and meditative quests
- 👥 **Social**: People interaction challenges
- 🎨 **Creative**: Artistic and creative tasks
- 🎲 **Chaotic**: Unpredictable fun (or not) stuff
- ☕ **Cozy**: Comfortable relaxing activities
- 💪 **Fitness**: Physical activity quests
- 🔍 **Mystery**: Unknown challenges

---

## Troubleshooting

### Backend won't start?
```bash
# Make sure virtual env is activated
source venv/bin/activate

# Install deps
uv install -r requirements.txt

# Run it
python app.py
```

### CORS errors (Frontend can't reach Backend)?
- Ensure backend is running on `http://localhost:5000`
- Check `vite.config.js` proxy setup
- Refresh browser

### Port already in use?
```bash
# macOS/Linux
lsof -i :5000 && kill -9 <PID>

# Windows
netstat -ano | findstr :5000 && taskkill /PID <PID> /F
```

### Database locked?
```bash
cd backend
rm sidequest.db
python app.py  # Creates fresh database
```

---

## Adding More Quests

Edit `backend/quests.json`:

```json
{
  "id": 13,
  "title": "Your Epic Quest",
  "description": "Do something cool",
  "difficulty": "easy",
  "xp": 15,
  "category": "social"
}
```

That's it! Restart the backend and boom, new quest added.

---

## Contributing

Want to add quests, fix bugs, or have ideas? **Please do!**

1. **Add Quests**: Edit `quests.json` (easiest way to contribute!)
2. **Report Bugs**: Create an issue
3. **Feature Requests**: Speak it out loud, we all (well, me) need your ideas
4. **Code**: Fork and submit PRs


---

## Future Stuff We (I) Might (not) Add

- [ ] User authentication (login/password)
- [ ] Weekly boss quests (final bosses!)
- [ ] Friend leaderboards (but you need to have some first)
- [ ] Weather-aware quests ("it's raining, go jump in a puddle")
- [ ] Mobile app (React Native) (in a galaxy far, far away...)
- [ ] Social sharing (as an introvert, I'm nervous about this one)
- [ ] Achievement system (badges!)
- [ ] Habit tracking integration
- [ ] Custom quest categories

---

## Deployment

### Docker
```bash
docker-compose up
```

### Hosting Options
Just listing thing out, have no dirty hands ready  
- **Frontend**: Vercel (free!), Netlify, GitHub Pages, AWS S3
- **Backend**: Render (free tier!), Railway, Heroku, DigitalOcean

---

## License

MIT (do whatever you want with it honestly. I mean, I dont even need to add license part here but...)


---

**Start your next adventure today!** 🚀

P.S. If you're reading this, you're cool. 
