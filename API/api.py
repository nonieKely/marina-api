import os
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)
MARINA_BIN = os.getenv("MARINA_BIN", "../marina/marina")

def call_marina(formula: str) -> str:
    try:
        proc = subprocess.run([MARINA_BIN, formula],
                              capture_output=True,
                              text=True,
                              timeout=5)
    except FileNotFoundError:
        return f"Error: Marina binary not found at {MARINA_BIN}"
    except subprocess.TimeoutExpired:
        return "Error: Marina timed out"
    return proc.stdout.strip() or proc.stderr.strip()

@app.route("/marina", methods=["POST"])
def marina():
    data = request.get_json(silent=True)
    if not data or "formula" not in data:
        return jsonify(error="JSON body must contain 'formula'"), 400
    formula = data["formula"]
    result = call_marina(formula)
    return jsonify(result=result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
