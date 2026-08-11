from pathlib import Path
import os
from datetime import timedelta
from flask import Flask
from werkzeug.security import generate_password_hash

from app.models import inicializar_banco


def create_app() -> Flask:
    """Cria a aplicação CDCV."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "configure-a-secret-key-before-deployment"
    app.config["ADMIN_PASSWORD_HASH"] = generate_password_hash(os.environ.get("CDCV_ADMIN_PASSWORD", "admin123"))
    app.permanent_session_lifetime = timedelta(minutes=30)
    app.config["DATABASE"] = str(Path(app.instance_path) / "cdcv.sqlite3")
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    inicializar_banco(app.config["DATABASE"])

    from app.routes.admin import admin_bp
    from app.routes.public import public_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")
    return app
