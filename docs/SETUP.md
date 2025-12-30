# Setup Guide

**Author:** Mardonova Nigora  
**GitHub:** [https://github.com/mvrdonova](https://github.com/mvrdonova)

## Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- PostgreSQL 14 or higher
- OpenAI API key
- Telegram Bot token (optional, for bot features)

## Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set up environment variables:
Create a `.env` file in the backend directory:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/fitness_coach
OPENAI_API_KEY=your_openai_api_key_here
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

6. Create the database:
```bash
createdb fitness_coach
```

7. Run database migrations (if using Alembic):
```bash
# Initialize Alembic (first time only)
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head
```

Alternatively, the database tables will be created automatically on first run.

8. Start the backend server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Telegram Bot Setup

1. Create a Telegram bot:
   - Message @BotFather on Telegram
   - Use `/newbot` command
   - Follow instructions to get your bot token

2. Navigate to the telegram-bot directory:
```bash
cd telegram-bot
```

3. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

4. Set up environment variables:
Create a `.env` file:
```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
API_BASE_URL=http://localhost:8000
OPENAI_API_KEY=your_openai_api_key_here
```

5. Run the bot:
```bash
python bot.py
```

## Database Schema

The application uses the following main tables:
- `users` - User profiles and authentication
- `workout_plans` - Generated workout plans
- `nutrition_plans` - Generated nutrition plans
- `progress_entries` - Progress tracking data
- `budget_entries` - Budget tracking data

## Testing

### Backend API
Visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI)

### Frontend
- Home: `http://localhost:3000`
- Login: `http://localhost:3000/login`
- Register: `http://localhost:3000/register`
- Dashboard: `http://localhost:3000/dashboard`

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env file
- Verify database exists: `psql -l`

### OpenAI API Issues
- Verify your API key is correct
- Check your OpenAI account has credits
- Ensure API key has proper permissions

### Telegram Bot Issues
- Verify bot token is correct
- Ensure bot is started with `/start` command in Telegram
- Check network connectivity

### CORS Issues
- Ensure backend CORS settings include your frontend URL
- Check browser console for specific CORS errors

## Production Deployment

For production deployment:

1. Set `ENVIRONMENT=production` in environment variables
2. Use a strong `SECRET_KEY`
3. Configure proper CORS origins
4. Use a production database (not localhost)
5. Set up SSL/TLS certificates
6. Configure proper logging and monitoring
7. Use environment-specific configuration files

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
