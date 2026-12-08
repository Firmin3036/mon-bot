import telebot, os, threading
from flask import Flask
from telebot import types

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot en ligne !"

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Pronostic ⚽", "Aide ❓")
    bot.send_message(message.chat.id, "Salut ! Bot Pronostic V3 🚀\nEnvoie : Real,11,Barca,7", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "Aide ❓")
def aide(message):
    bot.reply_to(message, "Envoie : Equipe1,points1,Equipe2,points2\nExemple : Real,11,Barca,7")

@bot.message_handler(func=lambda m: True)
def pronostic(message):
    try:
        data = message.text.split(",")
        eq1 = data[0].strip()
        pts1 = int(data[1])
        eq2 = data[2].strip()
        pts2 = int(data[3])
        diff = abs(pts1 - pts2)
        total = pts1 + pts2
        if pts1 > pts2 + 3:
            resultat = f"Victoire {eq1}"
            confiance = "FORTE ✅✅" if diff >= 6 else "MOYENNE ✅"
        elif pts2 > pts1 + 3:
            resultat = f"Victoire {eq2}"
            confiance = "FORTE ✅✅" if diff >= 6 else "MOYENNE ✅"
        else:
            resultat = f"Nul ou Double Chance {eq1} / {eq2}"
            confiance = "FAIBLE ⚠️"
        if total >= 19:
            over = "Over 2.5 buts probable 🔥"
        elif total <= 10:
            over = "Under 2.5 buts probable 🧊"
        else:
            over = "Over 1.5 buts probable"
        bot.reply_to(message, f"⚽ {eq1} ({pts1} pts) vs {eq2} ({pts2} pts)\n\n🏆 PRONOSTIC : {resultat}\n📊 Confiance : {confiance}\n🥅 {over}")
    except:
        bot.reply_to(message, "Format incorrect. Envoie : Real,11,Barca,7")

def run_bot():
    bot.polling(non_stop=True)

threading.Thread(target=run_bot).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
