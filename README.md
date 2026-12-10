
# 🤖 AI WhatsApp AutoReply Bot

An AI-powered WhatsApp automation project that reads incoming chat messages, understands conversation context, generates natural replies using Groq AI, and automatically sends responses through WhatsApp Web.

## 🚀 Overview

The AI WhatsApp AutoReply Bot combines Python desktop automation with Large Language Models (LLMs) to automate conversational replies.

It reads visible WhatsApp chat text, identifies the latest sender and message, sends the conversation context to Groq AI, generates a personalized Hinglish response, and sends that response through the WhatsApp interface.

## ✨ Features

- **Automatic Message Detection:** Reads visible WhatsApp chat text.
- **Sender Identification:** Extracts sender names and messages using Regular Expressions.
- **AI-Powered Replies:** Uses Groq API with the `openai/gpt-oss-20b` model.
- **Conversation Context:** Provides chat history to the AI before generating a reply.
- **Hinglish Responses:** Generates natural Hindi-English conversational replies.
- **Personalized AI Personality:** Uses a friendly, funny, coder-style personality.
- **Automated Messaging:** Uses PyAutoGUI and Pyperclip to paste and send replies.
- **Duplicate Prevention:** Tracks the last replied message during execution.
- **Configurable Automation:** Allows screen coordinates to be adjusted.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | AI inference |
| OpenAI Python SDK | API communication |
| GPT-OSS-20B | Language model |
| PyAutoGUI | Desktop automation |
| Pyperclip | Clipboard operations |
| Regular Expressions | Message extraction |
| Time | Automation intervals |

## 🧠 How It Works

1. The bot waits for a predefined interval.
2. PyAutoGUI selects visible chat text in WhatsApp.
3. Pyperclip copies the selected conversation.
4. Regular Expressions identify the latest sender and message.
5. The bot checks whether the sender matches the configured sender.
6. Groq AI receives the conversation history.
7. The AI generates a short, natural Hinglish reply.
8. Pyperclip copies the generated response.
9. PyAutoGUI pastes and sends the reply through WhatsApp.

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[WhatsApp Web] --> B[PyAutoGUI]
    B --> C[Copy Chat Text]
    C --> D[Pyperclip]
    D --> E[Message Extraction]
    E --> F[Sender Verification]
    F --> G[Duplicate Check]
    G --> H[Groq AI API]
    H --> I[GPT-OSS-20B]
    I --> J[Generate Hinglish Reply]
    J --> K[Pyperclip]
    K --> L[PyAutoGUI]
    L --> M[Send WhatsApp Reply]
```

## 📂 Project Files

| File | Description |
|---|---|
| `01_get_cursor.py` | Initial screen-coordinate helper |
| `02_openai.py` | AI/API experimentation and integration |
| `03_bot.py` | Main WhatsApp automation bot |
| `.env.example` | Example environment configuration |
| `requirements.txt` | Python dependencies |

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/HrithiKKY/AI-WhatsApp-AutoReply-Bot.git
```

```bash
cd AI-Telegram-AutoReply-Bot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

Create a `.env` file in the project root.

Add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from:

https://console.groq.com/keys

Never upload your actual API key to GitHub.

### 5. Run the project

Open WhatsApp Web and navigate to the intended chat.

Make sure the chat is visible and adjust the screen coordinates inside `03_bot.py`.

Then run:

```bash
python 03_bot.py
```

## 🔐 Security

- API keys are stored in environment variables.
- Never commit `.env` files.
- Keep API credentials private.
- Review generated responses before enabling unattended messaging.

## ⚠️ Important Notes

- This project uses desktop GUI automation, not the official WhatsApp Business API.
- WhatsApp must be open and accessible on the desktop.
- Screen coordinates may need adjustment depending on display resolution.
- The current implementation is configured to reply only to `Rohan Das`.
- Duplicate prevention is stored in memory and resets when the program restarts.
- The bot sends replies automatically, so use it carefully.
- The project is experimental and is not intended for unrestricted unattended messaging.

## 🔮 Future Improvements

- Support multiple selected contacts.
- Improve message detection and parsing.
- Add persistent duplicate-message tracking.
- Add a graphical user interface.
- Add configurable reply personalities.
- Add logging and error monitoring.
- Improve message filtering and conversation handling.
- Explore official messaging API integration.

## 👨‍💻 Developer

**Hrithik**

Python | AI | Automation | Machine Learning

## ⭐ Support

If you find this project interesting, consider giving the repository a star!

GitHub Repository:

https://github.com/HrithiKKY/AI-WhatsApp-AutoReply-Bot

## 📄 License

This project is licensed under the MIT License.
