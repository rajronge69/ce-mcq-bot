import os, requests

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def send_quiz(mcq):
    r = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendPoll",
        json={
            "chat_id": CHAT_ID,
            "question": mcq["question"],
            "options": mcq["options"],
            "type": "quiz",
            "correct_option_id": mcq["correct_index"],
            "explanation": mcq["explanation"],
            "is_anonymous": True,
        },
        timeout=30,
    )
    r.raise_for_status()