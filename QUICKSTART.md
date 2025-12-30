# Quick Start Guide

**Author:** Mardonova Nigora  
**GitHub:** [https://github.com/mvrdonova](https://github.com/mvrdonova)

Get the AI Personal Fitness Coach up and running in minutes!

## Prerequisites Check

- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] PostgreSQL installed and running
- [ ] OpenAI API key (get one at https://platform.openai.com)
- [ ] Telegram Bot token (optional, get from @BotFather)

## 5-Minute Setup

### 1. Database Setup (1 minute)
```bash
createdb fitness_coach
```

### 2. Backend Setup (2 minutes)
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # Mac/Linux

pip install -r requirements.txt

# Create .env file
echo DATABASE_URL=postgresql://user:password@localhost:5432/fitness_coach > .env
echo OPENAI_API_KEY=your_key_here >> .env
echo SECRET_KEY=your_secret_key_here >> .env

# Start server
uvicorn main:app --reload
```

### 3. Frontend Setup (2 minutes)
```bash
cd frontend
npm install

# Create .env.local
echo NEXT_PUBLIC_API_URL=http://localhost:8000 > .env.local

# Start dev server
npm run dev
```

### 4. Test It Out!

1. Open http://localhost:3000
2. Click "Register" to create an account
3. Fill in your profile (age, weight, goals, budget)
4. Go to Dashboard → Generate Workout Plan
5. Check out Progress Tracking
6. Try the AI Chat feature!

## Optional: Telegram Bot

```bash
cd telegram-bot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Create .env
echo TELEGRAM_BOT_TOKEN=your_token >> .env
echo API_BASE_URL=http://localhost:8000 >> .env
echo OPENAI_API_KEY=your_key >> .env

python bot.py
```

Then message your bot on Telegram with `/start`

## Common Issues

**Database connection error?**
- Check PostgreSQL is running: `pg_isready`
- Verify DATABASE_URL in .env

**OpenAI API error?**
- Check your API key is correct
- Ensure you have credits in your OpenAI account

**Frontend can't connect to backend?**
- Verify backend is running on port 8000
- Check NEXT_PUBLIC_API_URL in .env.local
- Check CORS settings in backend/main.py

**Import errors in Python?**
- Make sure virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt`

## Next Steps

- Read `docs/SETUP.md` for detailed setup
- Check `docs/API.md` for API documentation
- Review `docs/ARCHITECTURE.md` for system design

## Need Help?

- Check the documentation in `docs/` folder
- Review error messages in terminal
- Ensure all environment variables are set correctly

Happy coding! 💪

---

## GitHub Submission Guidelines

- ✅ Clean repository structure
- ✅ Professional commit messages
- ✅ Full README file with all sections above
- ✅ Only 3–5 high-quality projects pinned
- ✅ No copy-paste or tutorial projects included

---

**End of Project Specification**
---
