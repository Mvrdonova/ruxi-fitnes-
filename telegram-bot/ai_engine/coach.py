import os
from openai import OpenAI
from typing import Optional
from sqlalchemy.orm import Session

class AICoach:
    """AI fitness coach for Telegram bot"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    async def generate_motivational_message(
        self, 
        user: Optional[object], 
        db: Optional[Session]
    ) -> str:
        """Generate a personalized motivational message"""
        prompt = """Generate a short, motivational fitness message (2-3 sentences). 
        Make it encouraging and uplifting."""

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

