from app.extensions import db
from tests.conftest import login_as

def test_admin_guard_blocks_students(client, student_user):
    login_as(client, student_user)
    resp = client.get("/admin/dashboard", follow_redirects=False)
    assert resp.status_code in (302, 303)
    assert "/student/dashboard" in resp.headers["Location"]

def test_admin_dashboard_lists_tasks(client, admin_user, make_task):
    make_task(title="Arrays 101")
    make_task(title="Loops Pro")
    login_as(client, admin_user)
    r = client.get("/admin/dashboard")
    body = r.get_data(as_text=True)
    assert r.status_code == 200
    assert "Arrays 101" in body
    assert "Loops Pro" in body

def test_add_task_creates_and_flashes(client, admin_user):
    login_as(client, admin_user)
    payload = {
        "title": "New Task",
        "description": "Solve a thing",
        "difficulty": "Medium",
        "xp_reward": 25,
        "expected_output": "42",
    }
    r = client.post("/admin/add", data=payload, follow_redirects=True)
    assert r.status_code == 200

    from app.models.task import Task
    assert Task.query.filter_by(title="New Task").first() is not None
    assert "Task added successfully!" in r.get_data(as_text=True)

def test_edit_task_updates_fields(client, admin_user, make_task):
    task = make_task(title="Edit Me", xp_reward=5, expected_output="foo")
    login_as(client, admin_user)
    payload = {
        "title": "Edited Title",
        "description": "Updated description",
        "difficulty": "Hard",
        "xp_reward": 50,
        "expected_output": "bar",
    }
    r = client.post(f"/admin/edit/{task.id}", data=payload, follow_redirects=True)
    assert r.status_code == 200

    from app.models.task import Task
    t = Task.query.get(task.id)
    assert t.title == "Edited Title"
    assert t.difficulty == "Hard"
    assert t.xp_reward == 50
    assert t.expected_output == "bar"
    assert "Task updated successfully!" in r.get_data(as_text=True)

def test_delete_task_removes_it(client, admin_user, make_task):
    task = make_task(title="To be deleted")
    login_as(client, admin_user)
    r = client.post(f"/admin/delete/{task.id}", follow_redirects=True)
    assert r.status_code == 200

    from app.models.task import Task
    assert Task.query.get(task.id) is None
    assert "Task deleted successfully!" in r.get_data(as_text=True)

def test_analytics_aggregates(client, admin_user, student_user, make_task, complete_task):
    t1 = make_task(title="A")
    t2 = make_task(title="B")
    complete_task(student_user, t1)
    complete_task(student_user, t2)

    login_as(client, admin_user)
    r = client.get("/admin/analytics")
    assert r.status_code == 200
    body = r.get_data(as_text=True)
    assert student_user.username in body
    assert str(student_user.xp) in body
    assert "2" in body  # completed tasks
