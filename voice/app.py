from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
from gtts import gTTS
from langdetect import detect, DetectorFactory
import os
import uuid

# make langdetect deterministic
DetectorFactory.seed = 0

app = Flask(__name__)


@app.route('/')
def index():
    return render_template("index.html")


@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text', '')
    target = data.get('language', 'en')

    # attempt to detect source language ourselves to avoid mis-detection
    try:
        detected = detect(text)
    except Exception:
        detected = 'auto'

    # if detection thinks the text is already in the target language, we
    # don't need to call the translator (prevents echoing when Google gets it wrong)
    if detected == target:
        translated_text = text
    else:
        # pass explicit source if we detected one, otherwise let Google auto
        src_lang = detected if detected != 'auto' else 'auto'
        translated_text = GoogleTranslator(
            source=src_lang,
            target=target
        ).translate(text)

    # Convert to speech (gTTS requires a supported language code)
    filename = f"static/audio/{uuid.uuid4()}.mp3"
    tts = gTTS(translated_text, lang=target)
    tts.save(filename)

    return jsonify({
        "original": text,
        "translated": translated_text,
        "audio": "/" + filename  # ensure URL is absolute so browser can fetch it
    })


if __name__ == "__main__":
    os.makedirs("static/audio", exist_ok=True)
    app.run(debug=True)