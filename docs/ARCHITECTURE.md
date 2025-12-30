# Architecture Overview

**Author:** Mardonova Nigora  
**GitHub:** [https://github.com/mvrdonova](https://github.com/mvrdonova)

## System Architecture

The AI Personal Fitness Coach platform consists of four main components:

### 1. Backend (FastAPI)
- **Location**: `backend/`
- **Technology**: Python, FastAPI, SQLAlchemy, PostgreSQL
- **Responsibilities**:
  - RESTful API endpoints
  - User authentication and authorization
  - Database operations
  - Integration with AI engine modules
  - Business logic

### 2. Frontend (Next.js)
- **Location**: `frontend/`
- **Technology**: Next.js 14, React, TypeScript, Tailwind CSS
- **Responsibilities**:
  - User interface and user experience
  - API communication
  - Data visualization (charts, progress tracking)
  - Client-side routing and state management

### 3. AI Engine
- **Location**: `backend/ai_engine/`
- **Technology**: OpenAI API, Python
- **Modules**:
  - `workout_generator.py` - Generates personalized workout plans
  - `nutrition_planner.py` - Creates nutrition and meal plans
  - `budget_analyzer.py` - Analyzes spending and provides cost-effective recommendations
  - `coach.py` - Interactive AI coaching chat

### 4. Telegram Bot
- **Location**: `telegram-bot/`
- **Technology**: python-telegram-bot, OpenAI API
- **Responsibilities**:
  - Real-time notifications and reminders
  - Interactive commands for users
  - Quick access to workout and nutrition plans
  - AI coaching via chat

## Data Flow

```
User → Frontend → Backend API → Database
                    ↓
                 AI Engine → OpenAI API
                    ↓
              Telegram Bot ← Backend API
```

## Database Schema

### Users Table
- Stores user profiles, authentication credentials, and preferences
- Links to all other tables via foreign keys

### Workout Plans Table
- Stores AI-generated workout routines
- JSON field for exercise details

### Nutrition Plans Table
- Stores meal plans and macro calculations
- JSON fields for meals and macros

### Progress Entries Table
- Tracks weight, body composition over time
- Used for analytics and chart generation

### Budget Entries Table
- Records fitness-related expenses
- Used for budget analysis and recommendations

## API Architecture

### Authentication
- JWT-based authentication
- OAuth2 password flow
- Token stored in localStorage (frontend)

### Endpoints Structure
- `/register` - User registration
- `/token` - Authentication
- `/me` - User profile management
- `/workout-plans` - Workout plan CRUD
- `/nutrition-plans` - Nutrition plan CRUD
- `/progress` - Progress tracking
- `/budget` - Budget management
- `/ai/chat` - AI coaching chat

## AI Integration

### OpenAI API Usage
- GPT-4 for generating personalized plans
- Structured JSON responses for consistency
- Fallback mechanisms for API failures
- Context-aware prompts based on user profile

### AI Prompt Engineering
- User context injection
- Goal-specific customization
- Safety considerations for health advice
- Budget-aware recommendations

## Security Considerations

1. **Authentication**: JWT tokens with expiration
2. **Password Hashing**: bcrypt for secure password storage
3. **CORS**: Configured for specific origins
4. **Input Validation**: Pydantic schemas for data validation
5. **SQL Injection**: SQLAlchemy ORM prevents SQL injection
6. **API Keys**: Stored in environment variables

## Scalability

### Current Architecture
- Monolithic backend (can be split into microservices)
- Single database (can be sharded)
- Direct OpenAI API calls (can be cached)

### Future Improvements
- Redis caching for AI responses
- Message queue for async processing
- CDN for frontend assets
- Database read replicas
- Microservices architecture

## Deployment Considerations

### Development
- Local PostgreSQL database
- Development API keys
- Hot reload for both frontend and backend

### Production
- Production database with backups
- Environment-specific configuration
- SSL/TLS certificates
- Monitoring and logging
- Rate limiting
- Error tracking

## Integration Points

1. **OpenAI API**: AI-powered recommendations
2. **Telegram Bot API**: Real-time notifications
3. **PostgreSQL**: Data persistence
4. **Frontend-Backend**: RESTful API communication

## Error Handling

- Graceful fallbacks for AI failures
- User-friendly error messages
- Logging for debugging
- Retry mechanisms for external APIs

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
