from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models.task import Task
from app.models.user import User
from app.models.task_completion import TaskCompletion
from app.extensions import db
from app.forms.task_form import TaskForm

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Admin route guard
def admin_required(view_func):
    @login_required
    def wrapper(*args, **kwargs):
        if current_user.role != 'admin':
            flash('You are not authorized to access this page.', 'danger')
            return redirect(url_for('student.dashboard'))
        return view_func(*args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

# Admin dashboard
@admin_bp.route('/dashboard')
@admin_required
def admin_dashboard():
    tasks = Task.query.all()
    return render_template('admin/dashboard.html', tasks=tasks)

# Add new task
@admin_bp.route('/add', methods=['GET', 'POST'])
@admin_required
def add_task():
    form = TaskForm()
    if form.validate_on_submit():
        new_task = Task(
            title=form.title.data,
            description=form.description.data,
            difficulty=form.difficulty.data,
            xp_reward=form.xp_reward.data,
            expected_output=form.expected_output.data  # Save expected output
        )
        db.session.add(new_task)
        db.session.commit()
        flash('Task added successfully!', 'success')
        return redirect(url_for('admin.admin_dashboard'))

    return render_template('admin/add_task.html', form=form)

# Edit task
@admin_bp.route('/edit/<int:task_id>', methods=['GET', 'POST'])
@admin_required
def edit_task(task_id):
    task = Task.query.get_or_404(task_id)
    form = TaskForm(obj=task)

    if form.validate_on_submit():
        # Update task fields including expected_output
        task.title = form.title.data
        task.description = form.description.data
        task.difficulty = form.difficulty.data
        task.xp_reward = form.xp_reward.data
        task.expected_output = form.expected_output.data
        db.session.commit()
        flash('Task updated successfully!', 'success')
        return redirect(url_for('admin.admin_dashboard'))

    return render_template('admin/edit_task.html', form=form)

# Delete task
@admin_bp.route('/delete/<int:task_id>', methods=['POST'])
@admin_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    flash('Task deleted successfully!', 'info')
    return redirect(url_for('admin.admin_dashboard'))

# Analytics route
@admin_bp.route('/analytics')
@admin_required
def analytics():
    users = User.query.filter_by(role='student').all()
    student_data = []

    for user in users:
        completed_tasks = TaskCompletion.query.filter_by(user_id=user.id).count()
        student_data.append({
            'username': user.username,
            'xp': user.xp,
            'badge': user.badge,
            'completed_tasks': completed_tasks
        })

    return render_template('admin/analytics.html', student_data=student_data)
