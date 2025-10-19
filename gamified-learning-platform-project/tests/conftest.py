# --- ensure project root is on sys.path (robust on Windows / nested folders) ---
import os, sys
from types import SimpleNamespace
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
# -------------------------------------------------------------------------------

import pytest
from app.extensions import db
from app import create_app

# Test config via env
os.environ.setdefault("TESTING", "1")
os.environ.setdefault("WTF_CSRF_ENABLED", "0")
os.environ.setdefault("SQLALCHEMY_DATABASE_URI", "sqlite:///test_db.sqlite")

@pytest.fixture(scope="session")
def app():
    app = create_app()
    uri = app.config.get("SQLALCHEMY_DATABASE_URI", "")
    assert "test_db.sqlite" in uri, f"Unexpected DB URI in tests: {uri}"
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        if uri.startswith("sqlite:///"):
            path = uri.replace("sqlite:///", "")
            try: os.remove(path)
            except OSError: pass

@pytest.fixture()
def client(app):
    return app.test_client()

@pytest.fixture(autouse=True)
def _clean_db(app):
    yield
    try:
        from app.models.task_completion import TaskCompletion
        from app.models.task import Task
        from app.models.user import User
        db.session.query(TaskCompletion).delete()
        db.session.query(Task).delete()
        db.session.query(User).delete()
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise

# ---------- factories: return lightweight proxies ----------
@pytest.fixture()
def admin_user(app):
    from app.models.user import User
    with app.app_context():
        u = User(email="admin1@example.com", username="admin1",
                 password="testpass", role="admin", xp=0, badge="Gold")
        db.session.add(u); db.session.commit()
        return SimpleNamespace(id=u.id, username=u.username, xp=u.xp, badge=u.badge, role=u.role)

@pytest.fixture()
def student_user(app):
    from app.models.user import User
    with app.app_context():
        u = User(email="alice@example.com", username="alice",
                 password="testpass", role="student", xp=10, badge="Bronze")
        db.session.add(u); db.session.commit()
        return SimpleNamespace(id=u.id, username=u.username, xp=u.xp, badge=u.badge, role=u.role)

@pytest.fixture()
def make_task(app):
    from app.models.task import Task
    def _make(**kwargs):
        t = Task(
            title=kwargs.get("title", "FizzBuzz"),
            description=kwargs.get("description", "Do a fizzbuzz"),
            difficulty=kwargs.get("difficulty", "Easy"),
            xp_reward=kwargs.get("xp_reward", 10),
            expected_output=kwargs.get("expected_output", "1 2 Fizz 4 Buzz"),
        )
        db.session.add(t); db.session.commit()
        return SimpleNamespace(id=t.id, title=t.title)
    return _make

@pytest.fixture()
def complete_task(app):
    from app.models.task_completion import TaskCompletion
    def _complete(user_proxy, task_proxy):
        tc = TaskCompletion(user_id=user_proxy.id, task_id=task_proxy.id)
        db.session.add(tc); db.session.commit()
        return SimpleNamespace(id=tc.id, user_id=user_proxy.id, task_id=task_proxy.id)
    return _complete

# --- Test auth helpers using test-only routes ---

def login_as(client, user_proxy):
    """Log in via test-only endpoint to avoid session edge cases."""
    r = client.get(f"/_test_login/{user_proxy.id}")
    assert r.status_code == 200, f"Login failed with status {r.status_code}"

def logout(client):
    client.get("/_test_logout")
