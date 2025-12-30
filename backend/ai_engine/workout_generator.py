import os
from openai import OpenAI
from typing import Dict, List, Any
from models import User
import json

class WorkoutGenerator:
    """AI-powered workout plan generator"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def generate_plan(self, user: User) -> Dict[str, Any]:
        """Generate a personalized workout plan based on user profile"""
        
        # Build user context
        user_context = self._build_user_context(user)
        
        # Create AI prompt
        prompt = f"""You are an expert fitness coach. Create a personalized workout plan for the following user:

{user_context}

Generate a 4-week workout plan with:
1. Daily workout routines (6 days per week, 1 rest day)
2. Specific exercises with sets, reps, and rest periods
3. Appropriate difficulty level based on their goals and current fitness level
4. Progressive overload plan

Return the response as a JSON object with this structure:
{{
    "duration_weeks": 4,
    "difficulty_level": "beginner|intermediate|advanced",
    "exercises": [
        {{
            "day": 1,
            "workout_name": "Upper Body Strength",
            "exercises": [
                {{
                    "name": "Push-ups",
                    "sets": 3,
                    "reps": "10-12",
                    "rest_seconds": 60,
                    "notes": "Focus on form"
                }}
            ]
        }}
    ]
}}

Make sure the plan is safe, effective, and aligned with their goals and any health conditions."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert fitness coach specializing in personalized workout plans."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            
            plan_data = json.loads(response.choices[0].message.content)
            return plan_data
            
        except Exception as e:
            # Fallback to a basic plan if AI fails
            return self._generate_fallback_plan(user)
    
    def _build_user_context(self, user: User) -> str:
        """Build a context string from user profile"""
        context_parts = []
        
        if user.age:
            context_parts.append(f"Age: {user.age}")
        if user.gender:
            context_parts.append(f"Gender: {user.gender}")
        if user.height:
            context_parts.append(f"Height: {user.height} cm")
        if user.weight:
            context_parts.append(f"Weight: {user.weight} kg")
        if user.fitness_goals:
            context_parts.append(f"Fitness Goals: {user.fitness_goals}")
        if user.health_conditions:
            context_parts.append(f"Health Conditions: {user.health_conditions}")
        
        return "\n".join(context_parts)
    
    def _generate_fallback_plan(self, user: User) -> Dict[str, Any]:
        """Generate a basic fallback plan if AI fails"""
        return {
            "duration_weeks": 4,
            "difficulty_level": "intermediate",
            "exercises": [
                {
                    "day": 1,
                    "workout_name": "Full Body",
                    "exercises": [
                        {"name": "Push-ups", "sets": 3, "reps": "10-12", "rest_seconds": 60},
                        {"name": "Squats", "sets": 3, "reps": "12-15", "rest_seconds": 60},
                        {"name": "Plank", "sets": 3, "reps": "30-60 seconds", "rest_seconds": 60}
                    ]
                }
            ]
        }
    
    def adjust_plan(self, user: User, current_plan: Dict, progress_data: Dict) -> Dict[str, Any]:
        """Adjust workout plan based on user progress"""
        prompt = f"""Based on the user's progress, adjust their workout plan:

Current Plan:
{json.dumps(current_plan, indent=2)}

Progress Data:
{json.dumps(progress_data, indent=2)}

User Profile:
{self._build_user_context(user)}

Provide an adjusted plan that:
1. Increases difficulty if they're progressing well
2. Maintains or reduces difficulty if they're struggling
3. Addresses any specific feedback or issues

Return as JSON with the same structure as the original plan."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert fitness coach who adjusts workout plans based on progress."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return current_plan  # Return original plan if adjustment fails

