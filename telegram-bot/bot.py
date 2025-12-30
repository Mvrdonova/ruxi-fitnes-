import os
import asyncio
from datetime import datetime, time
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
    CallbackContext
)
import requests
from ai_engine.coach import AICoach

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Store user sessions (in production, use a database)
user_sessions = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user
    welcome_message = f"""👋 Welcome to AI Personal Fitness Coach, {user.first_name}!

I'm here to help you achieve your fitness goals with personalized guidance.

Available commands:
/register - Register your account
/profile - View your profile
/workout - Get today's workout
/nutrition - Get nutrition recommendations
/progress - Log your progress
/budget - Check your budget analysis
/chat - Ask me anything about fitness
/help - Show all commands

Let's get started on your fitness journey! 💪"""
    
    await update.message.reply_text(welcome_message)


async def register(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /register command"""
    await update.message.reply_text(
        "To register, please visit our web app and create an account.\n"
        "Then use /link <your_email> to link your Telegram account.\n\n"
        "Or register via API at: http://localhost:3000/register"
    )


async def link_account(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Link Telegram account to user profile"""
    if not context.args:
        await update.message.reply_text("Usage: /link <your_email>")
        return
    
    email = context.args[0]
    chat_id = str(update.effective_chat.id)
    
    # In production, make API call to update user's telegram_chat_id
    await update.message.reply_text(
        f"Account linking feature coming soon!\n"
        f"Your Telegram ID: {chat_id}\n"
        f"Email: {email}"
    )


async def get_profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get user profile"""
    chat_id = str(update.effective_chat.id)
    
    # In production, fetch from API
    await update.message.reply_text(
        "Profile feature requires API integration.\n"
        "Please use the web app to view your full profile."
    )


async def get_workout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get today's workout"""
    chat_id = str(update.effective_chat.id)
    
    # In production, fetch from API
    workout_message = """🏋️ Today's Workout: Upper Body Strength

1. Push-ups: 3 sets x 10-12 reps (60s rest)
2. Dumbbell Rows: 3 sets x 10-12 reps (60s rest)
3. Shoulder Press: 3 sets x 8-10 reps (60s rest)
4. Bicep Curls: 3 sets x 12-15 reps (45s rest)
5. Tricep Dips: 3 sets x 10-12 reps (45s rest)

💡 Tip: Focus on proper form and controlled movements.

Use /progress to log your workout after completion!"""
    
    await update.message.reply_text(workout_message)


async def get_nutrition(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get nutrition recommendations"""
    nutrition_message = """🍎 Today's Nutrition Plan

Breakfast (500 cal):
- Oatmeal with berries and protein powder

Lunch (700 cal):
- Grilled chicken salad with quinoa

Dinner (600 cal):
- Salmon with sweet potato and vegetables

Snack (200 cal):
- Greek yogurt with nuts

Total: ~2000 calories
Macros: 150g protein, 200g carbs, 65g fats

Use /chat to ask about specific meals or alternatives!"""
    
    await update.message.reply_text(nutrition_message)


async def log_progress(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log progress entry"""
    await update.message.reply_text(
        "To log your progress, please use the web app or API.\n"
        "Format: /progress <weight> [body_fat%] [muscle_mass]\n\n"
        "Example: /progress 75.5 18.5 60.2"
    )


async def get_budget(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Get budget analysis"""
    budget_message = """💰 Budget Analysis

Monthly Budget: $200
Total Spent: $45
Remaining: $155

Recommendations:
- Consider resistance bands ($25) instead of gym membership
- Free bodyweight exercises are highly effective
- Meal prep can save money on food

Use /chat to ask about budget-friendly alternatives!"""
    
    await update.message.reply_text(budget_message)


async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Chat with AI coach"""
    message = update.message.text
    
    # Remove /chat command if present
    if message.startswith("/chat"):
        if len(context.args) > 0:
            message = " ".join(context.args)
        else:
            await update.message.reply_text(
                "Ask me anything about fitness, nutrition, or budget!\n"
                "Example: /chat How do I do proper push-ups?"
            )
            return
    
    # Show typing indicator
    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action="typing"
    )
    
    # Get AI response
    try:
        coach = AICoach()
        # In production, fetch user from database
        # For now, use a mock response
        response = await coach.generate_motivational_message(None, None)
        
        # In production, use actual chat method with user context
        ai_response = f"""💬 AI Coach Response:

{response}

Keep up the great work! 💪"""
        
        await update.message.reply_text(ai_response)
    except Exception as e:
        await update.message.reply_text(
            "I'm having trouble processing your question right now. "
            "Please try again later or use the web app."
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show help message"""
    help_text = """📚 Available Commands:

/start - Welcome message
/register - Register your account
/link <email> - Link Telegram to account
/profile - View your profile
/workout - Get today's workout
/nutrition - Get nutrition plan
/progress - Log your progress
/budget - Check budget analysis
/chat <question> - Ask AI coach anything
/help - Show this help message

💡 Tip: You can also just type your questions directly, and I'll respond!"""
    
    await update.message.reply_text(help_text)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle general messages as chat with AI"""
    if update.message.text and not update.message.text.startswith("/"):
        await chat(update, context)


async def send_daily_reminder(context: CallbackContext):
    """Send daily workout reminder"""
    # In production, fetch all users with telegram_chat_id
    # For now, this is a placeholder
    pass


async def send_weekly_summary(context: CallbackContext):
    """Send weekly progress summary"""
    # In production, fetch all users and send summaries
    pass


def main():
    """Start the bot"""
    if not TELEGRAM_BOT_TOKEN:
        print("Error: TELEGRAM_BOT_TOKEN not found in environment variables")
        return
    
    # Create application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("register", register))
    application.add_handler(CommandHandler("link", link_account))
    application.add_handler(CommandHandler("profile", get_profile))
    application.add_handler(CommandHandler("workout", get_workout))
    application.add_handler(CommandHandler("nutrition", get_nutrition))
    application.add_handler(CommandHandler("progress", log_progress))
    application.add_handler(CommandHandler("budget", get_budget))
    application.add_handler(CommandHandler("chat", chat))
    application.add_handler(CommandHandler("help", help_command))
    
    # Add message handler for general chat
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Schedule daily reminders (in production)
    # job_queue = application.job_queue
    # job_queue.run_daily(send_daily_reminder, time=time(hour=7, minute=0))
    # job_queue.run_weekly(send_weekly_summary, time=time(hour=9, minute=0), days=(0,))
    
    print("Bot is running...")
    # Run bot
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

