from __future__ import annotations

from flask import Flask, jsonify, request

from webapp.view import view

EXAMPLES = {
    "balance": "balance Fe + O2 -> Fe2O3",
    "check": "check H2 + O2 -> H2O",
    "molar_mass": "molar_mass H2SO4",
    "analyze": "analyze H2SO4",
    "help": "help",
}
MAX_TEXT = 500


def create_app() -> Flask:
    app = Flask(__name__, static_folder="static", static_url_path="")
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    @app.get("/api/examples")
    def examples():
        return jsonify(EXAMPLES)

    @app.post("/api/run")
    def api_run():
        body = request.get_json(silent=True)
        text = body.get("text") if isinstance(body, dict) else None
        if not isinstance(text, str) or len(text) > MAX_TEXT:
            return jsonify({"error": f"Send JSON with a 'text' string of at most {MAX_TEXT} characters."}), 400
        return jsonify(view(text))

    return app
