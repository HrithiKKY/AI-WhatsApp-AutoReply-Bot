
import os
import time
import re
import pyautogui
import pyperclip
from openai import OpenAI

# -------------------------------
# GROQ AI CONNECTION
# -------------------------------

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

if not os.environ.get("GROQ_API_KEY"):
    raise ValueError("Please set your GROQ_API_KEY first!")

# -------------------------------
# CHAT MESSAGE DETECTION
# -------------------------------

def get_last_message(chat_log):

    lines = [line.strip() for line in chat_log.splitlines() if line.strip()]

    for line in reversed(lines):
        match = re.search(r"\]\s*([^:]+):\s*(.*)", line)

        if match:
            sender = match.group(1).strip()
            message = match.group(2).strip()
            return sender, message, line

    return None, None, None


def generate_reply(chat_history):

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are Hrithk, an Indian coder.
                You speak Hindi and English naturally (Hinglish).
                You have a funny, friendly personality.
                You roast friends humorously, but never offensively.
                
                Analyze the conversation and reply to the
                latest incoming message only.
                
                Keep replies short and natural.
                Output only the reply text.
                """
            },
            {
                "role": "user",
                "content": chat_history
            }
        ]
    )

    return completion.choices[0].message.content.strip()


# -------------------------------
# WHATSAPP AUTOMATION
# -------------------------------

pyautogui.FAILSAFE = True

last_replied_message = None

print("WhatsApp AI AutoReply Bot Started!")

# IMPORTANT: Adjust these coordinates for your screen.
# Your screen resolution is 1920 x 1080.
# These are example positions and must be calibrated.

while True:

    try:

        time.sleep(5)

        # Select WhatsApp chat text
        pyautogui.moveTo(500, 200)
        pyautogui.dragTo(1200, 800, duration=1)

        # Copy chat
        pyautogui.hotkey("ctrl", "c")
        time.sleep(1)

        chat_history = pyperclip.paste()

        if not chat_history.strip():
            continue

        sender, message, last_line = get_last_message(chat_history)

        print("Latest sender:", sender)
        print("Latest message:", message)

        # Reply only to Rohan Das
        if sender != "Rohan Das":
            continue

        # Avoid duplicate replies
        if last_line == last_replied_message:
            continue

        print("Generating AI reply...")

        response = generate_reply(chat_history)

        print("Naruto:", response)

        # Copy AI response
        pyperclip.copy(response)

        # CLICK THE WHATSAPP MESSAGE INPUT BOX
        # Replace coordinates with your actual input box position.
        pyautogui.click(1000, 950)

        time.sleep(1)

        # Paste response
        pyautogui.hotkey("ctrl", "v")

        time.sleep(1)

        # Send message
        pyautogui.press("enter")

        last_replied_message = last_line

        print("Reply sent successfully!")

        time.sleep(3)

    except Exception as e:

        print("Error:", e)
        time.sleep(5)
