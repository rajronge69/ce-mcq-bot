import json, random, time
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

from generator import generate_mcqs
from telegram_bot import send_quiz

TOPICS = ["Surveying", "RCC Design", "Soil Mechanics",
          "Fluid Mechanics", "Transportation Engineering",
          "Steel Structures", "Estimation and Costing",
          "Environmental Engineering"]

POSTED = Path(__file__).resolve().parent.parent / "posted.json"

def load_posted():
    if POSTED.exists():
        return json.loads(POSTED.read_text(encoding="utf-8"))
    return []

def save_posted(questions):
    POSTED.write_text(json.dumps(questions[-200:], indent=2),
                      encoding="utf-8")

if __name__ == "__main__":
    posted = load_posted()
    topic = random.choice(TOPICS)
    print(f"Topic: {topic}")

    mcqs = generate_mcqs(topic, 5, avoid=posted)
    for mcq in mcqs:
        if mcq["question"] in posted:
            continue
        send_quiz(mcq)
        posted.append(mcq["question"])
        time.sleep(3)

    save_posted(posted)
    print("Done")