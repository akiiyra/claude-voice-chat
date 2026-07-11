import os

from dotenv import load_dotenv
from flask import Flask, jsonify
from elevenlabs import ElevenLabs

load_dotenv()

app = Flask(__name__)
elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

@app.route("/api/token")
def get_token():
    response = elevenlabs.conversational_ai.conversations.get_webrtc_token(
        agent_id=os.getenv("SPEECH_ENGINE_ID"),
    )
    return jsonify(token=response.token)

if __name__ == "__main__":
    app.run(port=3002)
