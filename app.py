from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)



LANG_CODES = {
    "English": "en-GB",
    "Spanish": "es-ES",
    "French": "fr-FR",
    "German": "de-DE",
    "Italian": "it-IT",
    "Portuguese": "pt-PT",
    "Russian": "ru-RU",
    "Japanese": "ja-JP",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Korean": "ko-KR",
    "Arabic": "ar-SA",
    "Hindi": "hi-IN",
    "Tamil": "ta-IN",
    "Telugu": "te-IN",
    "Bengali": "bn-IN",
    "Urdu": "ur-PK",
    "Dutch": "nl-NL",
    "Polish": "pl-PL",
    "Swedish": "sv-SE",
    "Turkish": "tr-TR",
    "Vietnamese": "vi-VN",
    "Thai": "th-TH",
    "Indonesian": "id-ID",
    "Greek": "el-GR",
    "Hebrew": "he-IL",
    "Ukrainian": "uk-UA"
}

LANGUAGES = list(LANG_CODES.keys())


@app.route("/")
def home():
    return render_template("index.html", languages=LANGUAGES)


@app.route("/translate", methods=["POST"])
def translate():
    data     = request.get_json()
    text     = data.get("text", "").strip()
    src_lang = data.get("src_lang", "auto")
    tgt_lang = data.get("tgt_lang", "English")

    if not text:
        return jsonify({"error": "No text provided"}), 400

    tgt_code = LANG_CODES.get(tgt_lang, "en-GB")

    # If auto detect, use English as source default
    if src_lang == "auto":
        lang_pair = f"autodetect|{tgt_code}"
    else:
        src_code  = LANG_CODES.get(src_lang, "en-GB")
        lang_pair = f"{src_code}|{tgt_code}"

    try:
        url    = "https://api.mymemory.translated.net/get"
        params = {
            "q":        text,
            "langpair": lang_pair,
            "de":       "nandhini.28ad@licet.ac.in"  # optional email = higher limit
        }
        res    = requests.get(url, params=params, timeout=10)
        result = res.json()

        if result.get("responseStatus") != 200:
            msg = result.get("responseDetails", "Translation failed")
            return jsonify({"error": msg}), 400

        translation = result["responseData"]["translatedText"]

        return jsonify({
            "translation": translation,
            "detected":    ""
        })

    except requests.exceptions.Timeout:
        return jsonify({"error": "Request timed out. Please try again."}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
