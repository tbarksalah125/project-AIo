from flask import Flask, request, jsonify
import requests
import os

API_KEY = os.getenv("OPENAI_API_KEY")
URL = "https://api.openai.com/v1/responses"

app = Flask(__name__)

def call_llm(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "gpt-5-nano",
        "input": prompt
    }

    response = requests.post(URL, headers=headers, json=data)

    if response.status_code != 200:
        return response.text

    return response.json()["output"][0]["content"][0]["text"]


def generate_story(text: str) -> str:
    prompt = f"""
حوّل النص التالي إلى قصة تعليمية مبسطة لطالب إعدادي:

{text}

الشروط:
- قصة قصيرة وممتعة
- شرح الفكرة داخل القصة
- في النهاية ملخص في سطرين
"""
    return call_llm(prompt)


def generate_questions(text: str) -> str:
    prompt = f"""
النص:
{text}

اكتب 3 إلى 5 أسئلة بسيطة لقياس الفهم.
"""
    return call_llm(prompt)


@app.route("/")
def home():
    return "Smart Study API is running 🚀"


@app.route("/story", methods=["POST"])
def story():
    data = request.get_json()
    text = data.get("prompt")

    if not text:
        return jsonify({"error": "Missing prompt"}), 400

    result = generate_story(text)
    return jsonify({"result": result})


@app.route("/question", methods=["POST"])
def question():
    data = request.get_json()
    text = data.get("prompt")

    if not text:
        return jsonify({"error": "Missing prompt"}), 400

    result = generate_questions(text)
    return jsonify({"result": result})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)