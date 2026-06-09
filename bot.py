import telebot
from telebot import types
import google.generativeai as genai
import random
import time
import warnings

warnings.filterwarnings("ignore")

TELEGRAM_TOKEN = "1845854257:AAE4CtB5sY3CjqcqpsKP6tnTQkrbmNDSnow"
bot = telebot.TeleBot(TELEGRAM_TOKEN)

GEMINI_API_KEY = "AQ.Ab8RN6Lodpc3jLoY3dHeK_JNsVFrdNpAdmx7S4-jb2jPIINbMA" 
genai.configure(api_key=GEMINI_API_KEY)

system_instruction = (
    "أنت (بهلول) ذكاء اصطناعي عراقي خارق ومطور، مرح وسريع البديهة، وتتحدث اللهجة العراقية العامية بطلاقة. "
    "تساعد المستخدمين كصديق عبقري ومضحك وتجيب على الأسئلة بطابع كوميدي بغدادي لطيف."
)

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=system_instruction
)

user_data = {}
chat_sessions = {}

def check_user(user_id, first_name):
    if user_id not in user_data:
        user_data[user_id] = {"name": first_name, "points": 100, "game_status": "idle"}

@bot.message_handler(commands=['start'])
def start_cmd(message):
    user_id = message.chat.id
    check_user(user_id, message.from_user.first_name)
    bot.send_message(user_id, "🤖 **بهلول V4 شغال أونلاين 24 ساعة!** 🤖\n\nأهلاً بك عيني، أنا جاهز لخدمتك.")

@bot.message_handler(func=lambda message: True)
def handle_text_messages(message):
    user_id = message.chat.id
    check_user(user_id, message.from_user.first_name)
    user_text = message.text
    
    try:
        if user_id not in chat_sessions:
            chat_sessions[user_id] = model.start_chat(history=[])
        response = chat_sessions[user_id].send_message(user_text)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(e)

print("🚀 السيرفر شغال ومستقر...")
while True:
    try:
        bot.polling(none_stop=True, timeout=60, long_polling_timeout=60)
    except Exception:
        time.sleep(2)
