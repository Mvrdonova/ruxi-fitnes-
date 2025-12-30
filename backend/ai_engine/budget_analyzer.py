import os
from openai import OpenAI
from typing import Dict, List, Any, Optional
from models import User, BudgetEntry
import json

class BudgetAnalyzer:
    """AI-powered budget analysis and recommendations"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def analyze_budget(
        self, 
        user: User, 
        budget_entries: Optional[List[BudgetEntry]] = None
    ) -> Dict[str, Any]:
        """Analyze user budget and provide cost-effective recommendations"""
        
        user_context = self._build_user_context(user)
        spending_summary = self._summarize_spending(budget_entries or [])
        
        prompt = f"""You are a financial fitness advisor. Analyze the user's fitness budget and provide recommendations:

{user_context}

Current Spending:
{spending_summary}

Provide:
1. Analysis of current spending patterns
2. Cost-effective alternatives for fitness equipment, subscriptions, or services
3. Recommendations that fit within their budget
4. Tips to optimize fitness spending

Return as JSON:
{{
    "total_spent": 0,
    "budget_remaining": 0,
    "spending_analysis": "Analysis text",
    "recommendations": [
        {{
            "category": "equipment",
            "item": "Resistance bands",
            "cost": 25,
            "benefit": "Versatile home workout equipment",
            "alternative_to": "Gym membership"
        }}
    ],
    "tips": ["Tip 1", "Tip 2"]
}}"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a financial fitness advisor helping users optimize their fitness spending."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            
            analysis = json.loads(response.choices[0].message.content)
            
            # Add calculated fields
            total_spent = sum(entry.amount for entry in (budget_entries or []))
            budget_remaining = (user.budget or 0) - total_spent
            
            analysis["total_spent"] = total_spent
            analysis["budget_remaining"] = budget_remaining
            
            return analysis
            
        except Exception as e:
            return self._generate_fallback_analysis(user, budget_entries or [])
    
    def _build_user_context(self, user: User) -> str:
        """Build a context string from user profile"""
        context_parts = []
        
        if user.budget:
            context_parts.append(f"Monthly Budget: ${user.budget}")
        if user.fitness_goals:
            context_parts.append(f"Fitness Goals: {user.fitness_goals}")
        if user.height and user.weight:
            context_parts.append(f"Body Stats: {user.height}cm, {user.weight}kg")
        
        return "\n".join(context_parts)
    
    def _summarize_spending(self, entries: List[BudgetEntry]) -> str:
        """Summarize spending by category"""
        if not entries:
            return "No spending recorded yet."
        
        by_category = {}
        for entry in entries:
            if entry.category not in by_category:
                by_category[entry.category] = 0
            by_category[entry.category] += entry.amount
        
        summary_parts = []
        for category, total in by_category.items():
            summary_parts.append(f"{category}: ${total:.2f}")
        
        return "\n".join(summary_parts)
    
    def _generate_fallback_analysis(
        self, 
        user: User, 
        entries: List[BudgetEntry]
    ) -> Dict[str, Any]:
        """Generate a basic fallback analysis if AI fails"""
        total_spent = sum(entry.amount for entry in entries)
        budget_remaining = (user.budget or 0) - total_spent
        
        return {
            "total_spent": total_spent,
            "budget_remaining": budget_remaining,
            "spending_analysis": "Track your spending to get personalized recommendations.",
            "recommendations": [
                {
                    "category": "equipment",
                    "item": "Resistance bands",
                    "cost": 25,
                    "benefit": "Affordable and versatile",
                    "alternative_to": "Expensive gym equipment"
                }
            ],
            "tips": [
                "Consider home workouts to save on gym memberships",
                "Buy equipment second-hand when possible",
                "Focus on free bodyweight exercises"
            ]
        }
    
    def suggest_alternatives(
        self, 
        user: User, 
        item_name: str, 
        current_cost: float
    ) -> List[Dict[str, Any]]:
        """Suggest cost-effective alternatives for a specific item"""
        prompt = f"""Suggest 3-5 cost-effective alternatives for: {item_name} (current cost: ${current_cost})

User Budget: ${user.budget or 0}
Fitness Goals: {user.fitness_goals or 'General fitness'}

Return as JSON:
{{
    "alternatives": [
        {{
            "name": "Alternative name",
            "cost": 0,
            "savings": 0,
            "pros": ["Pro 1", "Pro 2"],
            "cons": ["Con 1"]
        }}
    ]
}}"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You help users find cost-effective fitness alternatives."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return result.get("alternatives", [])
        except Exception as e:
            return []

