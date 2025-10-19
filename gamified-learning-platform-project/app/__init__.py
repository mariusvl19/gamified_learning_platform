import os
from flask import Flask
from dotenv import load_dotenv
from app.extensions import db, login_manager, migrate

# Load environment variables before app is created
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Only print API key outside tests (keeps pytest output clean)
    if not app.config.get('TESTING'):
        print("Loaded API Key:", app.config.get('OPENAI_API_KEY'))

    # Initialise extensions
    db.init_app(app)
    login_manager.init_app(app)
    # Optional but nice: tell Flask-Login where to redirect unauthenticated users
    login_manager.login_view = "auth.login"

    # Import models
    from app.models.user import User
    from app.models.task import Task
    from app.models.task_completion import TaskCompletion

    # Initialise migration AFTER importing models
    migrate.init_app(app, db)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.student import student_bp
    from app.routes.admin import admin_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(admin_bp)

    # ----------------- TEST-ONLY HELPERS -----------------
    # These make authentication deterministic in pytest.
    if app.config.get("TESTING"):
        from flask_login import login_user, logout_user
        from flask import abort

        @app.get("/_test_login/<int:user_id>")
        def _test_login(user_id: int):
            user = User.query.get(user_id)
            if not user:
                return abort(404)
            # Force a fresh login for this request/session
            login_user(user, remember=True, force=True, fresh=True)
            return "ok", 200

        @app.get("/_test_logout")
        def _test_logout():
            logout_user()
            return "ok", 200
    # ----------------------------------------------------

    return app
