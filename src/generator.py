import json, os, time
from google import genai

PROMPT = """Generate {n} multiple-choice questions on {topic} for
civil engineering exam preparation. Return ONLY a JSON list:
[{{"question": "...", "options": ["A","B","C","D"],
"correct_index": 0, "explanation": "..."}}]
Rules: 4 options, one correct answer, question under 250 characters,
each option under 100 characters, explanation under 200 characters.
{avoid}"""

def is_valid(m):
    try:
        return (
            len(m["options"]) == 4
            and 0 <= m["correct_index"] <= 3
            and len(m["question"]) <= 300
            and all(len(o) <= 100 for o in m["options"])
            and len(m["explanation"]) <= 200
        )
    except (KeyError, TypeError):
        return False

def parse(text):
    text = text.replace("```json", "").replace("```", "").strip()
    return [m for m in json.loads(text) if is_valid(m)]

def generate_mcqs(topic, n=5, avoid=None, retries=3):
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    model = os.environ.get("GEMINI_MODEL") or "gemini-3.5-flash-lite"
    avoid_text = ""
    if avoid:
        avoid_text = "Do not repeat these questions:\n" + "\n".join(avoid[-20:])
    prompt = PROMPT.format(n=n, topic=topic, avoid=avoid_text)

    for attempt in range(1, retries + 1):
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            mcqs = parse(response.text)
            if mcqs:
                return mcqs
            print(f"Attempt {attempt}: no valid questions, retrying")
        except Exception as e:
            print(f"Attempt {attempt} failed: {e}")
        time.sleep(5 * attempt)
    raise RuntimeError("Could not generate valid MCQs after retries")