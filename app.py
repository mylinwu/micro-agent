"""Flask-based AI Agent Application."""

import os
from typing import Any

from flask import Flask, request, jsonify
from openrouter import OpenRouter

# Constants
MODEL_NAME = "openai/gpt-oss-20b"
COMPLETE_PREFIX = "DONE:"
COMMAND_PREFIX = "CMD:"
DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 5000


def load_file(filepath: str) -> str:
    """Load and return file content."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


# Initialize Flask app and OpenRouter client
app = Flask(__name__)
client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY"))

# Load configuration files
agent_prompt = load_file("Agent.md")
skill_prompt = load_file("SKILL.md")
index_html = load_file("index.html")

# Initialize message history
messages: list[dict[str, str]] = [
    {"role": "system", "content": agent_prompt + skill_prompt}
]


@app.get("/")
def index() -> str:
    """Serve the index page."""
    return index_html


@app.post("/chat")
def chat() -> Any:
    """Handle chat requests and execute agent commands."""
    user_input = request.json["message"]
    print(f"[USER] {user_input}")
    messages.append({"role": "user", "content": user_input})
    steps = []

    while True:
        response = client.chat.send(model=MODEL_NAME, messages=messages)
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print(f"\033[32m[AI] {reply}\033[0m")
        steps.append({"type": "ai", "content": reply})

        # Check if task is complete
        if reply.strip().startswith(COMPLETE_PREFIX):
            break

        # Check if there's a command to execute
        if COMMAND_PREFIX not in reply:
            break

        # Execute command and capture result
        command = reply.strip().split(COMMAND_PREFIX)[1].strip()
        command_result = os.popen(command).read()
        print(f"[AGENT] Executed: {command_result}")
        steps.append({"type": "cmd", "content": command_result})
        messages.append({"role": "user", "content": f"Executed: {command_result}"})

    return jsonify(steps=steps)


if __name__ == "__main__":
    app.run(host=DEFAULT_HOST, debug=True, port=DEFAULT_PORT)
