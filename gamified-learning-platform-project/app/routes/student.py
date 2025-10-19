from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from app.models.task import Task
from app.models.task_completion import TaskCompletion
from app.models.user import User  
from app.extensions import db
from app.utils.validate import validate_code_with_gpt  # Import validation function

student_bp = Blueprint('student', __name__, url_prefix='/student')

# Helper to assign badge and level
def assign_badge_and_level(user):
    xp = user.xp or 0

    # Assign badge
    if xp >= 90:
        user.badge = 'Gold'
    elif xp >= 60:
        user.badge = 'Silver'
    elif xp >= 30:
        user.badge = 'Bronze'
    else:
        user.badge = None

    # Assign level
    if xp >= 90:
        user.level = 4
    elif xp >= 60:
        user.level = 3
    elif xp >= 30:
        user.level = 2
    else:
        user.level = 1

# Dashboard Route
@student_bp.route('/dashboard', endpoint='dashboard')
@login_required
def dashboard():
    difficulty = request.args.get('difficulty')
    tasks = Task.query.filter_by(difficulty=difficulty).all() if difficulty else Task.query.all()

    xp = current_user.xp or 0
    assign_badge_and_level(current_user)
    badge = current_user.badge or 'None'
    level = current_user.level or 1

    return render_template('student/dashboard.html', tasks=tasks, xp=xp, badge=badge, level=level)

# Task Detail + Submission Route
@student_bp.route('/task/<int:task_id>', methods=['GET', 'POST'])
@login_required
def task_detail(task_id):
    task = Task.query.get_or_404(task_id)

    if request.method == 'POST':
        submitted_code = request.form.get("code")

        if not submitted_code.strip():
            flash("Please enter some code before submitting.", "danger")
        else:
            already_done = TaskCompletion.query.filter_by(user_id=current_user.id, task_id=task.id).first()

            if already_done:
                flash("✅ You've already completed this task. XP was already awarded.", "info")
            else:
                # Validate code before awarding XP
                is_valid, feedback = validate_code_with_gpt(submitted_code, task.expected_output)

                if is_valid:
                    completion = TaskCompletion(user_id=current_user.id, task_id=task.id)
                    db.session.add(completion)

                    current_user.xp = (current_user.xp or 0) + task.xp_reward
                    assign_badge_and_level(current_user)

                    db.session.commit()
                    flash(f"🎉 Correct! You earned {task.xp_reward} XP.", "success")
                else:
                    flash(f"❌ Incorrect: {feedback}", "danger")

            return redirect(url_for('student.dashboard'))

    return render_template('student/task_detail.html', task=task)

# Leaderboard Route
@student_bp.route('/leaderboard', endpoint='leaderboard')
@login_required
def leaderboard():
    students = User.query.filter_by(role='student').order_by(User.xp.desc()).all()

    # Dynamically assign level and badge before rendering
    for user in students:
        assign_badge_and_level(user)

    return render_template('student/leaderboard.html', students=students)
