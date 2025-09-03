from flask import Flask
from flask_cors import CORS
from openai import OpenAI
from flask import request
from prompt import LAWYER_ADVISOR_PROMPT
from dotenv import load_dotenv
from flask import jsonify
import os


load_dotenv()

OPEN_AI = os.getenv("OPENAI_API_KEY")
API_KEY = os.getenv("API_KEY")
client = OpenAI(api_key=OPEN_AI)

application = Flask(__name__)
CORS(application)
OPEN_AI = os.getenv("OPENAI_API_KEY")
API_KEY = os.getenv("API_KEY")
if not OPEN_AI:
    raise RuntimeError("Open_api key missing")
if not API_KEY:
    raise RuntimeError("Api key is missing")


def authenticate(req):
    api_key = req.headers.get("api_key")
    if api_key != API_KEY:
        return "API key is wrong"


@application.route("/")
def hello_world():
    return "allooooo, World"


@application.post("/chatbot")
def lawyer_chatbot():
    if not authenticate(request):
        return jsonify({"ok": False, "error": "Unauthorized"}), 401

    payload = request.get_json(silent=True) or {}
    history = payload.get("messages") or []
    messages = [{"role": "system", "content": LAWYER_ADVISOR_PROMPT}]
    messages.extend(history)
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.4
        )
        reply = completion.choices[0].message.content
        return jsonify({"ok": True, "assistant": reply}), 200

    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500


if __name__ == "__main__":
    application.run(host="0.0.0.0", port=8000, debug=True)
