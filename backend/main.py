from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Optional
import os
from dotenv import load_dotenv

from database import SessionLocal, engine, Base
from models import User, WorkoutPlan, NutritionPlan, ProgressEntry, BudgetEntry
from schemas import (
    UserCreate, UserResponse, UserUpdate,
    WorkoutPlanCreate, WorkoutPlanResponse,
    NutritionPlanCreate, NutritionPlanResponse,
    ProgressEntryCreate, ProgressEntryResponse,
    BudgetEntryCreate, BudgetEntryResponse,
    Token, UserProfile
)
from auth import get_current_user, create_access_token, verify_password, get_password_hash
from ai_engine.workout_generator import WorkoutGenerator
from ai_engine.nutrition_planner import NutritionPlanner
from ai_engine.budget_analyzer import BudgetAnalyzer

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Personal Fitness Coach API",
    description="AI-powered fitness and wellness platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
async def root():
    return {"message": "AI Personal Fitness Coach API"}


@app.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user_data.password)
    db_user = User(
        email=user_data.email,
        hashed_password=hashed_password,
        full_name=user_data.full_name,
        age=user_data.age,
        gender=user_data.gender,
        height=user_data.height,
        weight=user_data.weight,
        fitness_goals=user_data.fitness_goals,
        health_conditions=user_data.health_conditions,
        budget=user_data.budget,
        telegram_chat_id=user_data.telegram_chat_id
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@app.post("/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Authenticate user and return access token"""
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return current_user


@app.put("/me", response_model=UserResponse)
async def update_user_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update user profile"""
    for field, value in user_update.dict(exclude_unset=True).items():
        setattr(current_user, field, value)
    db.commit()
    db.refresh(current_user)
    return current_user


@app.get("/profile/analysis", response_model=UserProfile)
async def get_user_profile_analysis(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get AI-analyzed user profile with recommendations"""
    workout_generator = WorkoutGenerator()
    nutrition_planner = NutritionPlanner()
    budget_analyzer = BudgetAnalyzer()
    
    # Generate initial recommendations
    workout_plan = workout_generator.generate_plan(current_user)
    nutrition_plan = nutrition_planner.generate_plan(current_user)
    budget_recommendations = budget_analyzer.analyze_budget(current_user)
    
    return {
        "user": current_user,
        "workout_recommendations": workout_plan,
        "nutrition_recommendations": nutrition_plan,
        "budget_recommendations": budget_recommendations
    }


@app.post("/workout-plans", response_model=WorkoutPlanResponse, status_code=status.HTTP_201_CREATED)
async def create_workout_plan(
    plan_data: WorkoutPlanCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new workout plan"""
    workout_generator = WorkoutGenerator()
    plan = workout_generator.generate_plan(current_user)
    
    db_plan = WorkoutPlan(
        user_id=current_user.id,
        plan_name=plan_data.plan_name or "AI Generated Plan",
        exercises=plan.get("exercises", []),
        duration_weeks=plan.get("duration_weeks", 4),
        difficulty_level=plan.get("difficulty_level", "intermediate")
    )
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan


@app.get("/workout-plans", response_model=List[WorkoutPlanResponse])
async def get_workout_plans(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all workout plans for current user"""
    plans = db.query(WorkoutPlan).filter(WorkoutPlan.user_id == current_user.id).all()
    return plans


@app.get("/workout-plans/{plan_id}", response_model=WorkoutPlanResponse)
async def get_workout_plan(
    plan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific workout plan"""
    plan = db.query(WorkoutPlan).filter(
        WorkoutPlan.id == plan_id,
        WorkoutPlan.user_id == current_user.id
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Workout plan not found")
    return plan


@app.post("/nutrition-plans", response_model=NutritionPlanResponse, status_code=status.HTTP_201_CREATED)
async def create_nutrition_plan(
    plan_data: NutritionPlanCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new nutrition plan"""
    nutrition_planner = NutritionPlanner()
    plan = nutrition_planner.generate_plan(current_user)
    
    db_plan = NutritionPlan(
        user_id=current_user.id,
        plan_name=plan_data.plan_name or "AI Generated Nutrition Plan",
        daily_calories=plan.get("daily_calories", 2000),
        macros=plan.get("macros", {}),
        meals=plan.get("meals", [])
    )
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan


@app.get("/nutrition-plans", response_model=List[NutritionPlanResponse])
async def get_nutrition_plans(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all nutrition plans for current user"""
    plans = db.query(NutritionPlan).filter(NutritionPlan.user_id == current_user.id).all()
    return plans


@app.post("/progress", response_model=ProgressEntryResponse, status_code=status.HTTP_201_CREATED)
async def create_progress_entry(
    entry_data: ProgressEntryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a progress tracking entry"""
    db_entry = ProgressEntry(
        user_id=current_user.id,
        weight=entry_data.weight,
        body_fat_percentage=entry_data.body_fat_percentage,
        muscle_mass=entry_data.muscle_mass,
        notes=entry_data.notes
    )
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


@app.get("/progress", response_model=List[ProgressEntryResponse])
async def get_progress_entries(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = 30
):
    """Get progress tracking entries"""
    entries = db.query(ProgressEntry).filter(
        ProgressEntry.user_id == current_user.id
    ).order_by(ProgressEntry.created_at.desc()).limit(limit).all()
    return entries


@app.post("/budget", response_model=BudgetEntryResponse, status_code=status.HTTP_201_CREATED)
async def create_budget_entry(
    entry_data: BudgetEntryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a budget tracking entry"""
    db_entry = BudgetEntry(
        user_id=current_user.id,
        category=entry_data.category,
        amount=entry_data.amount,
        description=entry_data.description
    )
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


@app.get("/budget", response_model=List[BudgetEntryResponse])
async def get_budget_entries(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get budget tracking entries"""
    entries = db.query(BudgetEntry).filter(
        BudgetEntry.user_id == current_user.id
    ).order_by(BudgetEntry.created_at.desc()).all()
    return entries


@app.get("/budget/analysis")
async def get_budget_analysis(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get AI budget analysis and recommendations"""
    budget_analyzer = BudgetAnalyzer()
    entries = db.query(BudgetEntry).filter(
        BudgetEntry.user_id == current_user.id
    ).all()
    analysis = budget_analyzer.analyze_budget(current_user, entries)
    return analysis


@app.post("/ai/chat")
async def ai_coach_chat(
    message: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Chat with AI fitness coach"""
    from ai_engine.coach import AICoach
    
    coach = AICoach()
    response = await coach.chat(current_user, message, db)
    return {"response": response}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

