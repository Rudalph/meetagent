# app.py
from flask import Flask, request, jsonify, send_file
from tts import generate_tts  # You can create a function using pyttsx3 or API
import os
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/speak', methods=['POST'])
def speak():
    data = request.json
    text = data['text']

    # Generate TTS audio
    audio_file = generate_tts(text)  # returns path to .wav or .mp3
    return jsonify({"audio_url": f"/audio/{os.path.basename(audio_file)}"})

@app.route('/audio/<filename>')
def serve_audio(filename):
    return send_file(f"audio/{filename}", mimetype="audio/wav")

if __name__ == "__main__":
    app.run(debug=True)
