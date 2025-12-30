import os
from openai import OpenAI
from typing import Dict, Any
from models import User
from sqlalchemy.orm import Session
import json

class AICoach:
    """AI fitness coach for interactive chat"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    async def chat(
        self, 
        user: User, 
        message: str, 
        db: Session
    ) -> str:
        """Chat with AI coach about fitness, nutrition, or budget"""
        
        # Get user context and recent progress
        user_context = self._build_user_context(user)
        recent_progress = self._get_recent_progress_summary(db, user.id)
        
        system_prompt = """You are a friendly, knowledgeable AI fitness coach. You help users with:
- Exercise form and technique
- Nutrition and meal planning
- Budget-friendly fitness options
- Motivation and encouragement
- Answering fitness-related questions

Be conversational, supportive, and provide practical advice. Keep responses concise but informative."""
        
        user_prompt = f"""User Profile:
{user_context}

Recent Progress:
{recent_progress}

User Question: {message}

Provide a helpful, personalized response."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.8,
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return "I'm having trouble processing your request right now. Please try again later."
    
    def _build_user_context(self, user: User) -> str:
        """Build a context string from user profile"""
        context_parts = []
        
        if user.full_name:
            context_parts.append(f"Name: {user.full_name}")
        if user.age:
            context_parts.append(f"Age: {user.age}")
        if user.gender:
            context_parts.append(f"Gender: {user.gender}")
        if user.height and user.weight:
            context_parts.append(f"Stats: {user.height}cm, {user.weight}kg")
        if user.fitness_goals:
            context_parts.append(f"Goals: {user.fitness_goals}")
        if user.budget:
            context_parts.append(f"Budget: ${user.budget}/month")
        
        return "\n".join(context_parts) if context_parts else "New user"
    
    def _get_recent_progress_summary(self, db: Session, user_id: int) -> str:
        """Get a summary of recent progress entries"""
        from models import ProgressEntry
        
        recent_entries = db.query(ProgressEntry).filter(
            ProgressEntry.user_id == user_id
        ).order_by(ProgressEntry.created_at.desc()).limit(3).all()
        
        if not recent_entries:
            return "No progress entries yet."
        
        summary_parts = []
        for entry in reversed(recent_entries):  # Oldest first
            parts = [f"Weight: {entry.weight}kg"]
            if entry.body_fat_percentage:
                parts.append(f"Body Fat: {entry.body_fat_percentage}%")
            summary_parts.append(f"{entry.created_at.strftime('%Y-%m-%d')}: {', '.join(parts)}")
        
        return "\n".join(summary_parts)
    
    async def generate_motivational_message(self, user: User, db: Session) -> str:
        """Generate a personalized motivational message"""
        user_context = self._build_user_context(user)
        
        prompt = f"""Generate a short, personalized motivational message (2-3 sentences) for this user:

{user_context}

Make it encouraging, specific to their goals, and uplifting."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a motivational fitness coach."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=150
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            return "Keep pushing forward! You're doing great! 💪"

