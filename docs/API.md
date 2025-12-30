# API Documentation

**Author:** Mardonova Nigora  
**GitHub:** [https://github.com/mvrdonova](https://github.com/mvrdonova)

## Base URL
```
http://localhost:8000
```

## Authentication

Most endpoints require authentication using Bearer tokens. Include the token in the Authorization header:
```
Authorization: Bearer <your_access_token>
```

## Endpoints

### Authentication

#### Register User
```http
POST /register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "full_name": "John Doe",
  "age": 30,
  "gender": "male",
  "height": 180,
  "weight": 75,
  "fitness_goals": "Lose weight and build muscle",
  "health_conditions": "None",
  "budget": 200,
  "telegram_chat_id": "optional"
}
```

#### Login
```http
POST /token
Content-Type: application/x-www-form-urlencoded

username=user@example.com&password=securepassword
```

Response:
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

### User Profile

#### Get Current User
```http
GET /me
Authorization: Bearer <token>
```

#### Update User Profile
```http
PUT /me
Authorization: Bearer <token>
Content-Type: application/json

{
  "weight": 73,
  "fitness_goals": "Updated goals"
}
```

#### Get Profile Analysis
```http
GET /profile/analysis
Authorization: Bearer <token>
```

### Workout Plans

#### Create Workout Plan
```http
POST /workout-plans
Authorization: Bearer <token>
Content-Type: application/json

{
  "plan_name": "My Workout Plan"
}
```

#### Get All Workout Plans
```http
GET /workout-plans
Authorization: Bearer <token>
```

#### Get Specific Workout Plan
```http
GET /workout-plans/{plan_id}
Authorization: Bearer <token>
```

### Nutrition Plans

#### Create Nutrition Plan
```http
POST /nutrition-plans
Authorization: Bearer <token>
Content-Type: application/json

{
  "plan_name": "My Nutrition Plan"
}
```

#### Get All Nutrition Plans
```http
GET /nutrition-plans
Authorization: Bearer <token>
```

### Progress Tracking

#### Create Progress Entry
```http
POST /progress
Authorization: Bearer <token>
Content-Type: application/json

{
  "weight": 75.5,
  "body_fat_percentage": 18.5,
  "muscle_mass": 60.2,
  "notes": "Feeling great!"
}
```

#### Get Progress Entries
```http
GET /progress?limit=30
Authorization: Bearer <token>
```

### Budget

#### Create Budget Entry
```http
POST /budget
Authorization: Bearer <token>
Content-Type: application/json

{
  "category": "equipment",
  "amount": 50.00,
  "description": "Resistance bands"
}
```

#### Get Budget Entries
```http
GET /budget
Authorization: Bearer <token>
```

#### Get Budget Analysis
```http
GET /budget/analysis
Authorization: Bearer <token>
```

### AI Chat

#### Chat with AI Coach
```http
POST /ai/chat?message=How do I do proper push-ups?
Authorization: Bearer <token>
```

Response:
```json
{
  "response": "To do proper push-ups..."
}
```

## Error Responses

All errors follow this format:
```json
{
  "detail": "Error message"
}
```

Common status codes:
- `400` - Bad Request
- `401` - Unauthorized
- `404` - Not Found
- `500` - Internal Server Error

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
