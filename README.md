# Conversational Speech Engine (Voice + LLM)

Talk to an AI companion with your voice. You speak, it hears you, and it talks back.

ElevenLabs handles the listening (speech → text) and the talking (text → speech).
Claude (Anthropic) is the brain that decides what to say.

> This is a personal project I built out of curiosity, just to learn how it all
> fits together. That's also why the AI's personality has some personal details
> baked into it — it was made for me to talk to, not as a polished product.

## What you need first

- Python installed
- Node.js installed (for the web page)
- [ngrok](https://ngrok.com) installed
- API keys for **ElevenLabs** and **Anthropic**

## Setup (do this once)

1. Create a file called `.env` in this folder and put your keys in it:

   ```
   ELEVENLABS_API_KEY=your_key_here
   ANTHROPIC_API_KEY=your_key_here
   SPEECH_ENGINE_ID=your_seng_id_here
   ```

2. Install the Python parts:

   ```
   pip install -r requirements.txt
   ```

3. Install the web page parts:

   ```
   cd client
   npm install
   ```

## Running it (4 terminals, in this order)

| Terminal | Command | What it does |
|----------|---------|--------------|
| 1 | `ngrok http 3001` | Gives your computer a public web address |
| 2 | `python server.py` | The voice server (talks to Claude) |
| 3 | `python token_server.py` | Hands the web page a secure login token |
| 4 | `cd client` then `npm run dev` | The web page with the buttons |

Then open the web page address that Terminal 4 prints, click **Start conversation**,
allow the microphone, and start talking.

## Heads up: the ngrok address changes

Every time you restart ngrok, it gives you a NEW web address. When that happens,
put the new address into `create_engine.py` and run it once to update things,
otherwise the voice won't connect.
