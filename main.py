
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.getenv("9178642993:AAFZr4KXWtWUQ-kYidhSQLHRDudrGVRvRhU", "")
WEBHOOK_URL = os.getenv("https://zaka-ai-telegram-bot.onrender.com", "").rstrip("/")
WEBHOOK_SECRET = os.getenv("zaka_secret_2026_abc789", "")

API = f"https://api.telegram.org/bot{BOT_TOKEN}/"

def telegram(method, data):
    return requests.post(
        API + method,
        json=data,
        timeout=20
    )

def send_message(chat_id, text, keyboard=None):
    data = {
        "chat_id": chat_id,
        "text": text
    }
    if keyboard:
        data["reply_markup"] = keyboard
    telegram("sendMessage", data)

def main_menu():
    return {
        "inline_keyboard": [
            [
                {"text": "🤖 AI Chat", "callback_data": "chat"},
                {"text": "💻 Coding", "callback_data": "coding"}
            ],
            [
                {"text": "🌐 Website Builder", "callback_data": "website"},
                {"text": "📁 File Assistant", "callback_data": "files"}
            ],
            [
                {"text": "🔍 Internet Search", "callback_data": "search"},
                {"text": "🎨 Image AI", "callback_data": "image"}
            ],
            [
                {"text": "👤 Tài khoản", "callback_data": "account"}
            ]
        ]
    }

def handle_update(update):
    if "message" in update:
        msg = update["message"]
        chat_id = msg["chat"]["id"]
        user = msg.get("from", {})
        text = msg.get("text", "")

        if text == "/start":
            send_message(
                chat_id,
                "👋 Chào mừng đến với Zaka AI Assistant!\n\n"
                "Chọn chức năng bên dưới:",
                main_menu()
            )

        elif text == "/help":
            send_message(
                chat_id,
                "/start - Mở menu\n"
                "/help - Hướng dẫn\n"
                "/id - Xem ID Telegram"
            )

        elif text == "/id":
            send_message(chat_id, f"ID của bạn: {user.get('id')}")

        elif text == "/admin":
            admin_id = os.getenv("ADMIN_ID", "")
            if str(user.get("id")) == admin_id and admin_id:
                send_message(chat_id, "🛠️ ADMIN PANEL\nBot đang hoạt động.")
            else:
                send_message(chat_id, "⛔ Bạn không có quyền admin.")

        else:
            send_message(
                chat_id,
                "🤖 Zaka AI đã nhận tin nhắn!\n\n"
                "AI Chat sẽ được tích hợp ở bước tiếp theo."
            )

    elif "callback_query" in update:
        query = update["callback_query"]
        chat_id = query["message"]["chat"]["id"]
        data = query.get("data", "")

        telegram("answerCallbackQuery", {
            "callback_query_id": query["id"]
        })

        features = {
            "chat": "🤖 AI Chat",
            "coding": "💻 Coding Agent",
            "website": "🌐 Website Builder",
            "files": "📁 File Assistant",
            "search": "🔍 Internet Search",
            "image": "🎨 Image Generation",
            "account": f"👤 ID: {query['from']['id']}"
        }

        send_message(
            chat_id,
            features.get(data, "Chức năng không tồn tại.")
            + "\n\nTính năng đang được phát triển."
        )

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "online",
        "service": "Zaka AI Telegram Bot"
    })

@app.route("/webhook", methods=["POST"])
def webhook():
    if WEBHOOK_SECRET:
        secret = request.headers.get(
            "X-Telegram-Bot-Api-Secret-Token", ""
        )
        if secret != WEBHOOK_SECRET:
            return jsonify({"error": "Unauthorized"}), 403

    update = request.get_json(silent=True) or {}

    try:
        handle_update(update)
    except Exception as e:
        app.logger.exception("Update error: %s", e)

    return jsonify({"ok": True})
    if not BOT_TOKEN:
    print("ERROR: BOT_TOKEN is missing")

elif not WEBHOOK_URL:
    print("ERROR: WEBHOOK_URL is missing")

else:
    try:
        webhook_data = {
            "url": WEBHOOK_URL + "/webhook"
        }

        if WEBHOOK_SECRET:
            webhook_data["secret_token"] = WEBHOOK_SECRET

        response = telegram("setWebhook", webhook_data)
        result = response.json()

        print("WEBHOOK SETUP RESULT:", result)

        if result.get("ok"):
            print("Webhook registered successfully!")
        else:
            print("Webhook registration failed!")

    except Exception as e:
        print("WEBHOOK ERROR:", str(e))

print("Zaka AI Bot server started.") 
