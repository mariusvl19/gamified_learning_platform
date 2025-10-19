from tests.conftest import login_as

def test_student_cannot_access_edit_or_delete(client, student_user, make_task):
    task = make_task()
    login_as(client, student_user)

    r1 = client.get(f"/admin/edit/{task.id}", follow_redirects=False)
    r2 = client.post(f"/admin/delete/{task.id}", follow_redirects=False)

    assert r1.status_code in (302, 303)
    assert "/student/dashboard" in r1.headers["Location"]
    assert r2.status_code in (302, 303)
    assert "/student/dashboard" in r2.headers["Location"]
