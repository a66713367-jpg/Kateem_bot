from flask import Flask, request
import telebot

# حط توكن البوت حقك هنا
TOKEN = "حط_التوكن_الجديد_هنا"

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route(f"/{TOKEN}", methods=["POST"])
def استقبال_الرسائل():
    bot.process_new_updates([telebot.types.Update.de_json(request.get_json())])
    return "تمام", 200

@app.route("/")
def الصفحة_الرئيسية():
    return "البوت شغال 100% ✅"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
