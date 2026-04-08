# 🎙️ SAP Help Centre — Voice Assistant

A voice-powered AI assistant for SAP questions, built with **LiveKit**, **Deepgram**, **OpenAI**, and a clean browser frontend.

You speak → AI listens → AI thinks → AI speaks back. All about SAP!

```
Your Voice → LiveKit → Deepgram (STT) → OpenAI GPT-4o (Brain) → OpenAI TTS → Your Speaker
```

---

## 📁 Project Structure

```
livekit/
├── backend/
│   ├── agent.py          ← The AI voice agent (STT + LLM + TTS pipeline)
│   ├── token_server.py   ← Gives browser a secure token to join LiveKit room
│   ├── requirements.txt  ← Python dependencies
│   └── .env              ← Your secret API keys (never commit this to GitHub!)
├── frontend/
│   └── index.html        ← The browser UI (no build step needed)
├── .gitignore
└── README.md
```

---

## 🧠 How It Works — For Beginners

Think of it like a phone call between your browser and an AI:

| Component | Role | What it does |
|-----------|------|--------------|
| **LiveKit** (Docker) | The Phone Line | Carries audio between your browser and the backend |
| **Deepgram** | The Ears | Converts your voice into text (Speech-to-Text) |
| **OpenAI GPT-4o** | The Brain | Reads your question, generates a SAP answer |
| **OpenAI TTS** | The Mouth | Converts the answer back into speech |
| **Token Server** | The Security Guard | Gives your browser permission to join the LiveKit room |
| **Frontend** | The UI | The webpage you see and interact with |

---

## ✅ Prerequisites

Before you start, make sure you have these installed:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) — to run the LiveKit server
- [Python 3.10+](https://www.python.org/downloads/) — to run the backend
- [Google Chrome](https://www.google.com/chrome/) — best browser for WebRTC (not Edge!)
- [VS Code](https://code.visualstudio.com/) — recommended code editor

---

## 🔑 Step 1 — Get Your API Keys

You need **3 free API keys**. Sign up and create a key on each platform:

| Service | Signup URL | Free Tier |
|---------|-----------|-----------|
| **OpenAI** | https://platform.openai.com/api-keys | Pay-per-use (very cheap with gpt-4o-mini) |
| **Deepgram** | https://console.deepgram.com/ | 200 free hours/month |
| **Cartesia** | https://play.cartesia.ai/ | Free tier available |

> **Note:** We use OpenAI for both LLM and TTS, so your OpenAI key handles two services!

---

## 🐳 Step 2 — Install Docker & Pull LiveKit

1. Download and install [Docker Desktop](https://www.docker.com/products/docker-desktop/)
2. Open Docker Desktop and make sure it is running
3. Open VS Code, create a folder called `livekit`, open it in VS Code
4. Open the terminal in VS Code and run:

```bash
docker pull livekit/livekit-server
```

---

## 🐍 Step 3 — Set Up Python Environment

In the VS Code terminal (inside your `livekit` folder):

```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows CMD)
"venv\Scripts\activate"

# Activate it (Mac/Linux)
source venv/bin/activate

# You should now see (venv) at the start of your terminal line
```

---

## 📂 Step 4 — Copy the Project Files

Copy the files from this repo into your `livekit` folder so it looks like this:

```
livekit/
├── backend/
│   ├── agent.py
│   ├── token_server.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   └── index.html
└── README.md
```

---

## 📦 Step 5 — Install Python Dependencies

```bash
cd backend

# Using uv (faster - recommended)
pip install uv
uv pip install -r requirements.txt

# OR using regular pip
pip install -r requirements.txt
```

> This installs the `livekit-agents` library and all plugins. May take 1-2 minutes.

---

## 🔐 Step 6 — Create Your .env File

In VS Code Explorer, **right-click** the `backend` folder → **New File** → name it `.env`

> ⚠️ On Windows, do NOT use `cp .env.example .env` — that is a Mac/Linux command.
> Just create the file manually in VS Code as described above.

Paste this inside and replace with your actual API keys:

```env
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
OPENAI_API_KEY=sk-your-actual-openai-key-here
DEEPGRAM_API_KEY=your-actual-deepgram-key-here
CARTESIA_API_KEY=your-actual-cartesia-key-here
```

Save the file with `Ctrl+S`.

> ⚠️ **IMPORTANT:** Never commit `.env` to GitHub! It contains your secret keys.
> The `.gitignore` file in this repo already excludes it.

---

## 🚀 Step 7 — Run the App

You need **4 terminals** open in VS Code. Click the `+` button in the terminal panel to open each new one.

Make sure your venv is active in each terminal — you should see `(venv)` at the start.

---

### Terminal 1 — Start LiveKit Server (Docker)

```bash
docker run --rm -p 7880:7880 -p 7881:7881/tcp -p 7882:7882/udp -e LIVEKIT_DEV=true livekit/livekit-server --dev --bind 0.0.0.0 --node-ip=127.0.0.1
```

✅ You should see:
```
starting in development mode
"API Key": "devkey", "API Secret": "secret"
starting LiveKit server
```

---

### Terminal 2 — Start Token Server

```bash
cd backend
python token_server.py
```

✅ You should see:
```
Token Server running on http://localhost:8880
```

---

### Terminal 3 — Start the Voice Agent

```bash
cd backend
python agent.py dev
```

✅ You should see:
```
starting worker
registered worker {"url": "ws://127.0.0.1:7880"}
```

---

### Terminal 4 — Start the Frontend

```bash
cd frontend
python -m http.server 3000
```

✅ You should see:
```
Serving HTTP on 0.0.0.0 port 3000
```

---

## 🌐 Step 8 — Open the App

1. Open **Google Chrome** (not Edge — Edge blocks WebRTC)
2. Go to: `http://localhost:3000`
3. Click the **blue orb** or **Connect** button
4. Allow **microphone access** when Chrome asks
5. Wait 2-3 seconds for the agent to join
6. **Start speaking!** Try: *"What is SAP S/4HANA?"*

---

## 🧪 Test the Token Server

Verify it is working by opening this in Chrome:

```
http://localhost:8880/token?room=sap-help-room&name=User
```

You should see a JSON response like:
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "url": "ws://127.0.0.1:7880"
}
```

If you see this — the token server is working perfectly ✅

---

## 🛑 How to Stop the App

Press `Ctrl+C` in each terminal:

- Terminal 1 → stops LiveKit Docker
- Terminal 2 → stops Token Server
- Terminal 3 → stops Voice Agent
- Terminal 4 → stops Frontend server

---

## 🔧 Troubleshooting

| Problem | Cause | Solution |
|---------|-------|----------|
| `'cp' is not recognized` | Windows doesn't have `cp` command | Create `.env` manually in VS Code (right-click → New File) |
| `cannot import name 'noise_cancellation'` | Plugin not installed | Use the latest `agent.py` from this repo |
| `ServerDisconnectedError` | LiveKit not binding to correct address | Use `--bind 0.0.0.0 --node-ip=127.0.0.1` in docker command |
| `TypeError: unsupported operand type for +` | Old `token_server.py` code | Use the latest `token_server.py` from this repo |
| `could not establish pc connection` | WebRTC UDP port not exposed | Use the full docker run command with `-p 7882:7882/udp` |
| `no audio frames were pushed` | Cartesia TTS voice ID issue | App now uses OpenAI TTS instead — no extra config needed |
| Works in Chrome but not Edge | Edge blocks WebRTC CDN libraries | Always use Google Chrome for this app |
| Laptop shuts down suddenly | Overheating — Docker + Python + Chrome uses heavy CPU | Place laptop on a hard flat surface, make sure vents are clear |
| Agent connects but no voice | TTS error | Check OpenAI API key is valid and has credits |

---

## 📖 What Each File Does

### `backend/agent.py`
The heart of the app. Uses the LiveKit Agents framework to run a pipeline:
- **Deepgram STT** — listens to your mic and converts speech to text
- **OpenAI GPT-4o-mini** — reads the text, generates a smart SAP answer
- **OpenAI TTS (alloy voice)** — converts the answer back to speech
- **Silero VAD** — Voice Activity Detection, knows when you start/stop speaking
- Has a detailed SAP system prompt covering S/4HANA, BTP, SuccessFactors, Ariba, and more

### `backend/token_server.py`
A simple HTTP server on port 8880. When the browser asks for a token, it creates a secure JWT (JSON Web Token) that lets the browser join the LiveKit room. Uses Python's built-in `http.server` — no extra framework needed.

### `frontend/index.html`
A single-file browser app — no build tools, no npm, no React. Just open it! Uses:
- LiveKit JavaScript SDK (loaded from CDN) to connect to the LiveKit room
- Mic capture and audio playback via WebRTC
- SAP-themed dark blue UI with orb animation and conversation transcript

### `backend/.env`
Your secret configuration file with API keys and LiveKit credentials.
**Never share this file or commit it to GitHub.**

---

## 🔒 GitHub — What NOT to Commit

Create a `.gitignore` file in your root `livekit/` folder with this content:

```gitignore
# Secret keys - never commit!
.env

# Python virtual environment
venv/
__pycache__/
*.pyc
*.pyo

# OS files
.DS_Store
Thumbs.db
```

---

## 📤 Pushing to GitHub for the First Time

```bash
# In your root livekit/ folder:
git init
git add .
git commit -m "Initial commit - SAP Voice Assistant"

# Create a new EMPTY repo on github.com, then:
git remote add origin https://github.com/YOUR_USERNAME/sap-voice-assistant.git
git branch -M main
git push -u origin main
```

> Make sure `.gitignore` is in place before pushing so your `.env` is never uploaded!

---

## 🗺️ Architecture Diagram

```
┌──────────────────────────────────────────────────────┐
│                    Your Browser                       │
│          (Chrome → http://localhost:3000)             │
│                                                       │
│    🎤 Mic ──► LiveKit JS SDK ──► 🔊 Speaker          │
└───────────────┬──────────────────────▲────────────────┘
                │ WebRTC Audio         │ WebRTC Audio
                ▼                      │
┌──────────────────────────────────────────────────────┐
│               LiveKit Server (Docker)                 │
│               ws://127.0.0.1:7880                     │
│    Ports: 7880 (WebSocket) 7881 (TCP) 7882 (UDP)     │
└───────────────┬──────────────────────▲────────────────┘
                │ audio stream         │ audio stream
                ▼                      │
┌──────────────────────────────────────────────────────┐
│               agent.py (Python)                       │
│                                                       │
│   🎤 Audio ──► Deepgram STT ──► text                 │
│                  text ──► OpenAI GPT-4o-mini ──► answer│
│                              answer ──► OpenAI TTS ──►│
└──────────────────────────────────────────────────────┘
                ▲
                │ JWT Token request
┌───────────────┴──────────────┐
│       token_server.py         │
│    http://localhost:8880      │
└───────────────────────────────┘
```

---

## 🌱 Future Improvements (Planned)

- [ ] Show live transcript — what you say and what the agent replies
- [ ] Add timestamps to conversation history
- [ ] Support multiple SAP topic modes (Basis, ABAP, Functional)
- [ ] Switch to Cartesia TTS for more natural voice
- [ ] Deploy to cloud (Railway, Render, or AWS)
- [ ] Add user authentication

---

## 📚 Useful Resources

- [LiveKit Agents Docs](https://docs.livekit.io/agents/)
- [LiveKit Python SDK on GitHub](https://github.com/livekit/agents)
- [Deepgram STT Docs](https://developers.deepgram.com/)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [SAP Help Portal](https://help.sap.com)

---

## 💡 Tips for Beginners

- Always read error messages carefully — they almost always tell you exactly what went wrong
- Run the 4 terminals **in order** — LiveKit first, then token server, then agent, then frontend
- Always use **Google Chrome** — Edge blocks the WebRTC libraries this app depends on
- If the laptop gets hot, stop everything and let it cool — Docker + Python + AI is CPU-heavy
- Your `.env` file is your most important file — keep it safe and never share it

---

> Built step by step with patience, debugging, and lots of terminal windows! 💪
