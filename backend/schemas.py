from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    fitness_goals: Optional[str] = None
    health_conditions: Optional[str] = None
    budget: Optional[float] = None
    telegram_chat_id: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    fitness_goals: Optional[str] = None
    health_conditions: Optional[str] = None
    budget: Optional[float] = None
    telegram_chat_id: Optional[str] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Workout Plan Schemas
class WorkoutPlanBase(BaseModel):
    plan_name: Optional[str] = None


class WorkoutPlanCreate(WorkoutPlanBase):
    pass


class WorkoutPlanResponse(WorkoutPlanBase):
    id: int
    user_id: int
    exercises: List[Dict[str, Any]]
    duration_weeks: int
    difficulty_level: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Nutrition Plan Schemas
class NutritionPlanBase(BaseModel):
    plan_name: Optional[str] = None


class NutritionPlanCreate(NutritionPlanBase):
    pass


class NutritionPlanResponse(NutritionPlanBase):
    id: int
    user_id: int
    daily_calories: float
    macros: Dict[str, float]
    meals: List[Dict[str, Any]]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Progress Entry Schemas
class ProgressEntryBase(BaseModel):
    weight: float
    body_fat_percentage: Optional[float] = None
    muscle_mass: Optional[float] = None
    notes: Optional[str] = None


class ProgressEntryCreate(ProgressEntryBase):
    pass


class ProgressEntryResponse(ProgressEntryBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Budget Entry Schemas
class BudgetEntryBase(BaseModel):
    category: str
    amount: float
    description: Optional[str] = None


class BudgetEntryCreate(BudgetEntryBase):
    pass


class BudgetEntryResponse(BudgetEntryBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Token Schema
class Token(BaseModel):
    access_token: str
    token_type: str


# User Profile with AI Analysis
class UserProfile(BaseModel):
    user: UserResponse
    workout_recommendations: Dict[str, Any]
    nutrition_recommendations: Dict[str, Any]
    budget_recommendations: Dict[str, Any]

