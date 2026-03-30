import telebot
from config import TOKEN
import database as db

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "🔥 Guild Bot Active!\n/add name\n/points name\n/top")

@bot.message_handler(commands=['add'])
def add(msg):
    name = msg.text.replace("/add ", "")
    db.add_member(name)
    bot.reply_to(msg, f"✅ {name} added")

@bot.message_handler(commands=['points'])
def points(msg):
    name = msg.text.split()[1]
    db.add_points(name)
    bot.reply_to(msg, f"⚡ {name} +10")

@bot.message_handler(commands=['top'])
def top(msg):
    data = db.get_leaderboard()
    text = "🏆 Leaderboard:\n"
    for i, (n, p) in enumerate(data):
        text += f"{i+1}. {n} - {p}\n"
    bot.reply_to(msg, text)

bot.polling()