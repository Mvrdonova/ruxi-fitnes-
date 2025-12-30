# AI Personal Fitness Coach

**Author:** Mardonova Nigora  
**GitHub:** [https://github.com/mvrdonova](https://github.com/mvrdonova)

## Project Overview

AI Personal Fitness Coach is a large-scale, AI-powered platform that analyzes users' physical condition, goals, habits, and budget to create a fully personalized fitness and wellness plan. The system combines intelligent workout routines, nutrition guidance, progress tracking, and spending optimization to help users achieve their health objectives efficiently. The platform integrates AI analytics and Telegram bot interaction for real-time coaching, reminders, and motivational support.

## What Does This Project Do?

AI-driven personal fitness and budget-aware coaching that:
- Generates personalized workout routines based on user goals and capabilities
- Provides dietary recommendations with macro and calorie calculations
- Tracks progress and performance metrics
- Analyzes spending on fitness-related services and keeps recommendations within budget
- Offers interactive AI coaching through Telegram bot for real-time guidance

## Why Did You Build It?

To help users achieve fitness goals efficiently while considering financial constraints. Many fitness apps ignore budget limitations, leading to unsustainable plans. This platform ensures recommendations are both effective and financially accessible.

## What Tech Did You Use?

- **Frontend**: Next.js + Tailwind CSS
- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **AI Engine**: OpenAI API + Python libraries (pandas, numpy, scikit-learn)
- **Bot**: Telegram Bot API

## Features

### User Profile & Needs Analysis
- Collects age, gender, height, weight, fitness goals, health conditions, and budget
- AI evaluates lifestyle habits, priorities, and financial constraints

### AI-Powered Fitness Plan Generator
- Generates daily and weekly workout routines
- Suggests meals and nutrition guidance with macro calculations
- Adjusts dynamically according to user progress and feedback

### Budget-Aware Recommendations
- Suggests fitness equipment, subscription services, or diet plans within budget
- Tracks expenses and provides AI insights on cost-effective alternatives

### Progress Tracking & Analytics
- Monitors workouts, repetitions, sets, weight changes, and body fat percentage
- Provides charts and analytics to visualize progress

### Telegram Bot Integration
- Sends daily workout reminders, meal notifications, and motivational messages
- Provides weekly progress summaries and AI-driven advice
- Enables quick user feedback to adjust plans in real time

### AI Coaching Chat
- Users can ask AI questions about exercises, diet, or budget
- AI explains concepts in simple language and provides alternative exercises

## Project Structure

```
ai-personal-fitness-coach/
├── backend/                 # FastAPI backend code
├── frontend/                # Next.js frontend
├── ai-engine/               # AI modules: workout generator, nutrition planner, budget analysis
├── telegram-bot/            # Bot integration and commands
├── docs/                    # Project documentation, diagrams, API specs
├── README.md                # Project overview & instructions
└── .env.example             # Environment variables template
```

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+
- OpenAI API key
- Telegram Bot token

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend Setup
```bash
cd frontend
npm install
```

### Database Setup
```bash
# Create database
createdb fitness_coach

# Run migrations
cd backend
alembic upgrade head
```

### Environment Variables
Copy `.env.example` to `.env` and fill in your credentials:
- `OPENAI_API_KEY`
- `TELEGRAM_BOT_TOKEN`
- `DATABASE_URL`
- `SECRET_KEY`

### Running the Application
```bash
# Backend (from backend directory)
uvicorn main:app --reload

# Frontend (from frontend directory)
npm run dev

# Telegram Bot (from telegram-bot directory)
python bot.py
```

## What Problems Did You Face & How Did You Solve It?

1. **Dynamic Plan Adaptation**: Ensuring AI recommendations adapt to user progress
   - **Solution**: Implemented progressive feedback loops with user interaction tracking

2. **Integrating Budget Analysis**: Making fitness recommendations budget-aware
   - **Solution**: Created a budget analyzer module that evaluates cost-effectiveness and suggests alternatives

3. **AI Recommendation Accuracy**: Ensuring AI provides safe and effective fitness advice
   - **Solution**: Tested AI models extensively, added validation layers, and incorporated medical safety checks

## What Did You Learn?

- Full-stack AI integration with OpenAI API
- User-centered design for fitness applications
- Budget-aware recommendation systems
- Telegram bot interaction and real-time notifications
- Progress tracking and analytics visualization
- Dynamic plan adjustment based on user feedback

## Key Advantages

- **Personalized AI**: Each user gets a plan tailored to goals, capabilities, and budget
- **Interactive & Motivational**: Telegram bot keeps users engaged
- **Scalable & Maintainable**: Clean repo structure for future features
- **Portfolio-ready**: Demonstrates full-stack development, AI, and real-world utility

## License

MIT

