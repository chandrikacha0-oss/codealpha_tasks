
from flask import Flask, render_template, request, jsonify
import requests
import html

app = Flask(__name__)

# Supported languages
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Telugu": "te",
    "Tamil": "ta",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Portuguese": "pt",
    "Russian": "ru"
}


@app.route("/")
def home():
    return render_template("index.html", languages=LANGUAGES)


@app.route("/translate", methods=["POST"])
def translate():

    data = request.get_json(silent=True) or {}

    text = data.get("text", "").strip()
    source = data.get("source", "")
    target = data.get("target", "")

    if not text:
        return jsonify({"error": "Please enter some text."}), 400

    if len(text) > 500:
        return jsonify({
            "error": "Please enter text containing no more than 500 characters."
        }), 400

    if source not in LANGUAGES.values():
        return jsonify({"error": "Invalid source language."}), 400

    if target not in LANGUAGES.values():
        return jsonify({"error": "Invalid target language."}), 400

    if source == target:
        return jsonify({
            "translated_text": text,
            "message": "Source and target languages are the same."
        })

    try:
        api_url = "https://api.mymemory.translated.net/get"

        params = {
            "q": text,
            "langpair": f"{source}|{target}"
        }

        response = requests.get(
            api_url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        result = response.json()

        if result.get("responseStatus") != 200:
            return jsonify({
                "error": "Translation service could not process your request."
            }), 502

        translated_text = result.get(
            "responseData", {}
        ).get("translatedText", "")

        if not translated_text:
            return jsonify({
                "error": "No translation was returned. Please try again."
            }), 502

        translated_text = html.unescape(translated_text)

        return jsonify({
            "translated_text": translated_text
        })

    except requests.Timeout:
        return jsonify({
            "error": "Translation request timed out. Please try again."
        }), 504

    except requests.RequestException:
        return jsonify({
            "error": "Unable to connect to the translation service. Check your internet connection."
        }), 502

    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid response from the translation service."
        }), 502


if __name__ == "__main__":
    app.run(debug=True)
