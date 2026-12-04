from datetime import datetime, timezone
import os
import socket

from flask import Flask, jsonify, render_template


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)

    app.config["APP_NAME"] = os.getenv("APP_NAME", "Flask DevOps Demo")
    app.config["APP_ENV"] = os.getenv("APP_ENV", "development")
    app.config["APP_VERSION"] = os.getenv("APP_VERSION", "1.0.0")
    app.config["START_TIME"] = datetime.now(timezone.utc)

    def _runtime_metadata() -> dict:
        now = datetime.now(timezone.utc)
        uptime_seconds = round((now - app.config["START_TIME"]).total_seconds(), 2)
        return {
            "app_name": app.config["APP_NAME"],
            "environment": app.config["APP_ENV"],
            "version": app.config["APP_VERSION"],
            "hostname": socket.gethostname(),
            "uptime_seconds": uptime_seconds,
            "timestamp": now.isoformat(),
        }

    @app.get("/")
    def index():
        return render_template("index.html", info=_runtime_metadata())

    @app.get("/health")
    def health():
        return jsonify(
            {
                "status": "ok",
                "environment": app.config["APP_ENV"],
                "version": app.config["APP_VERSION"],
            }
        ), 200

    @app.get("/api/info")
    def api_info():
        return jsonify(_runtime_metadata()), 200

    return app


app = create_app()


if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    app.run(host=host, port=port, debug=debug)
