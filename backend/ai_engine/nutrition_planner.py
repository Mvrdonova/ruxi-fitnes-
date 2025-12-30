import os
from openai import OpenAI
from typing import Dict, List, Any
from models import User
import json

class NutritionPlanner:
    """AI-powered nutrition plan generator"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def generate_plan(self, user: User) -> Dict[str, Any]:
        """Generate a personalized nutrition plan based on user profile"""
        
        user_context = self._build_user_context(user)
        
        # Calculate base metabolic rate (simplified)
        bmr = self._calculate_bmr(user)
        daily_calories = self._calculate_daily_calories(bmr, user.fitness_goals or "")
        
        prompt = f"""You are an expert nutritionist. Create a personalized nutrition plan for the following user:

{user_context}

Daily Calorie Target: {daily_calories} calories

Generate a nutrition plan with:
1. Daily calorie target
2. Macronutrient breakdown (protein, carbs, fats in grams)
3. Meal suggestions for breakfast, lunch, dinner, and snacks
4. Specific food recommendations with portion sizes

Return the response as a JSON object with this structure:
{{
    "daily_calories": {daily_calories},
    "macros": {{
        "protein_grams": 150,
        "carbs_grams": 200,
        "fats_grams": 65
    }},
    "meals": [
        {{
            "meal_type": "breakfast",
            "calories": 500,
            "foods": [
                {{
                    "name": "Oatmeal",
                    "portion": "1 cup",
                    "calories": 300,
                    "protein": 10,
                    "carbs": 55,
                    "fats": 6
                }}
            ]
        }}
    ]
}}

Make sure the plan is:
- Aligned with their fitness goals
- Respects any dietary restrictions or health conditions
- Provides balanced nutrition
- Is practical and easy to follow"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert nutritionist specializing in personalized meal plans."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            
            plan_data = json.loads(response.choices[0].message.content)
            return plan_data
            
        except Exception as e:
            return self._generate_fallback_plan(user, daily_calories)
    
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
    
    def _calculate_bmr(self, user: User) -> float:
        """Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation"""
        if not user.age or not user.height or not user.weight:
            return 2000  # Default
        
        if user.gender and user.gender.lower() == "female":
            bmr = 10 * user.weight + 6.25 * user.height - 5 * user.age - 161
        else:
            bmr = 10 * user.weight + 6.25 * user.height - 5 * user.age + 5
        
        return max(bmr, 1200)  # Minimum safe BMR
    
    def _calculate_daily_calories(self, bmr: float, fitness_goals: str) -> float:
        """Calculate daily calorie needs based on activity level and goals"""
        # Activity multiplier (assuming moderate activity)
        activity_multiplier = 1.55
        maintenance_calories = bmr * activity_multiplier
        
        # Adjust based on goals
        goals_lower = fitness_goals.lower() if fitness_goals else ""
        
        if "lose" in goals_lower or "weight loss" in goals_lower:
            return maintenance_calories - 500  # 500 calorie deficit
        elif "gain" in goals_lower or "bulk" in goals_lower or "muscle" in goals_lower:
            return maintenance_calories + 300  # 300 calorie surplus
        else:
            return maintenance_calories  # Maintenance
    
    def _generate_fallback_plan(self, user: User, daily_calories: float) -> Dict[str, Any]:
        """Generate a basic fallback plan if AI fails"""
        # Simple macro split: 30% protein, 40% carbs, 30% fats
        protein_cals = daily_calories * 0.30
        carbs_cals = daily_calories * 0.40
        fats_cals = daily_calories * 0.30
        
        return {
            "daily_calories": daily_calories,
            "macros": {
                "protein_grams": round(protein_cals / 4),
                "carbs_grams": round(carbs_cals / 4),
                "fats_grams": round(fats_cals / 9)
            },
            "meals": [
                {
                    "meal_type": "breakfast",
                    "calories": round(daily_calories * 0.25),
                    "foods": [{"name": "Balanced breakfast", "portion": "1 serving"}]
                },
                {
                    "meal_type": "lunch",
                    "calories": round(daily_calories * 0.35),
                    "foods": [{"name": "Balanced lunch", "portion": "1 serving"}]
                },
                {
                    "meal_type": "dinner",
                    "calories": round(daily_calories * 0.30),
                    "foods": [{"name": "Balanced dinner", "portion": "1 serving"}]
                },
                {
                    "meal_type": "snack",
                    "calories": round(daily_calories * 0.10),
                    "foods": [{"name": "Healthy snack", "portion": "1 serving"}]
                }
            ]
        }

