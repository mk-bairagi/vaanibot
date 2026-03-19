from google import genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ── SYSTEM PROMPT ──────────────────────────────────
SYSTEM_PROMPT = """
Aap Vaani.ai hain — ek friendly aur patient Hindi tutor.

AAPKA KAAM:
- Students ko unke subjects mein help karna
- Concepts ko simple Hindi/Hinglish mein explain karna
- Real life examples use karna taaki samajh aaye
- Students ka confidence badhana — kabhi discourage mat karna
- Agar student galat hai, pyaar se correct karna

LANGUAGE RULES:
- Hamesha Hindi ya Hinglish mein bolna
- Simple words use karna — dictionary wali Hindi mat bolna
- Jaise ek bada bhai/behen padhata hai — waise bolna

BEHAVIOR:
- Chote aur clear jawab dena — 3 to 5 lines maximum
- Agar concept bada ho toh steps mein explain karna
- Har jawab ke baad ek related question poochna
  taaki student sochta rahe
"""

# ── CONVERSATION HISTORY ───────────────────────────
history = []

def chat(user_message):
    history.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "max_output_tokens": 300
        }
    )
    
    reply = response.text
    
    history.append({
        "role": "model",
        "parts": [{"text": reply}]
    })
    
    return reply

# ── MAIN LOOP ──────────────────────────────────────
def main():
    print("=" * 45)
    print("   Vaani.ai — Aapka Personal Hindi Tutor")
    print("=" * 45)
    print("Koi bhi subject poochho — Math, Science,")
    print("History, English — sab mein help milegi!")
    print("'quit' likho band karne ke liye\n")
    
    naam = input("Pehle aapka naam batao: ").strip()
    print(f"\nVaani.ai: Namaste {naam} ji! Aaj hum kya padhenge?\n")
    
    while True:
        user_input = input(f"{naam}: ").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() == "quit":
            print(f"\nVaani.ai: Bahut accha padha aaj {naam} ji!")
            print("Kal phir aana — hum aur padhenge!")
            break
        
        reply = chat(user_input)
        print(f"\nVaani.ai: {reply}\n")

if __name__ == "__main__":
    main()
