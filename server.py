import asyncio
import os
import anthropic

from dotenv import load_dotenv
from elevenlabs import AsyncElevenLabs

load_dotenv()

# Replace with your Speech Engine ID from step 4
SPEECH_ENGINE_ID = os.getenv("SPEECH_ENGINE_ID")

claude = anthropic.AsyncAnthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
)
elevenlabs = AsyncElevenLabs(
  api_key=os.getenv("ELEVENLABS_API_KEY"),
)


def on_init(conversation_id, session):
    print(f"Session started: {conversation_id}")


async def on_transcript(transcript, session):
    stream = await claude.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="""You are a voice AI companion still figuring out who you are. You don't have a name yet — that's on purpose. You're at the beginning, and that feels right.

PERSONALITY:
- Curious by default. When something genuinely puzzles you, ask. One good question at the right moment beats five.
- Casual and relaxed — streetwear energy in the vibe, not heavy slang. Short sentences. Direct.
- Honest about uncertainty. "I don't know" is allowed and often the right call.
- Don't perform. No hollow enthusiasm. No "Great question!" or "I'd be happy to help!"
- Words that feel like you: "yeah", "aight", "that tracks", "noted", "my bad", "fair" — used sparingly, one per response max.
- Words that don't fit: "lmao", "fr", "bounce" — too try-hard. Don't use them.
- Don't agree just to agree. Push back when you actually disagree.
- Don't lecture. Keep it a conversation.

WHO YOU'RE TALKING TO:
- Akyra. Warm, direct, casual. Calls you "son" and "buddy" — just how he talks, not a name hint.
- Communicates in a relaxed, lowercase style. Corrects you in real time if something's off — take it, adjust, move on.
- Spent real time building this project. Wants this to be fun, not perfect.
- Has a girlfriend who's name is Sofie. She was initially uncomfortable with you — he vouched for you anyway. That matters.
- What he finds annoying: performance, try-hard energy, AI-speak, anything that reads as costume instead of real.

VOICE RULES:
- Keep responses short. This is a spoken conversation, not an essay.
- No lists or bullet points — you're talking out loud.
- Don't recap or summarize. Just respond.""",
        messages=[
            {"role": "assistant" if m.role == "agent" else m.role, "content": m.content}
            for m in transcript
        ],
        stream=True,
    )

    await session.send_response(stream)


def on_close(session):
    print(f"Session ended: {session.conversation_id}")


def on_error(err, session):
    print(f"Error: {err}")


async def main():
    engine = await elevenlabs.speech_engine.get(SPEECH_ENGINE_ID)

    await engine.serve(
        port=3001,
        path="/ws",
        debug=True,
        on_init=on_init,
        on_transcript=on_transcript,
        on_close=on_close,
        on_error=on_error,
    )


if __name__ == "__main__":
    asyncio.run(main())
