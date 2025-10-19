from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from app.forms.auth_forms import LoginForm, RegisterForm
from app.models.user import User
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Register Route
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        # Check if email already exists
        if User.query.filter_by(email=form.email.data).first():
            flash('Email already registered.', 'danger')
            return redirect(url_for('auth.register'))

        # Check if username already exists
        if User.query.filter_by(username=form.username.data).first():
            flash('Username already taken.', 'danger')
            return redirect(url_for('auth.register'))

        # Create and add new user (default role = student)
        new_user = User(
            username=form.username.data,
            email=form.email.data,
            password=generate_password_hash(form.password.data),
            role='student'  # Explicit default
        )
        db.session.add(new_user)
        db.session.commit()

        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html', form=form)

# Login Route
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()

        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash('Logged in successfully!', 'success')

            # Role-based redirection
            if user.role == 'admin':
                return redirect(url_for('admin.admin_dashboard'))  #  Must match route endpoint
            else:
                return redirect(url_for('student.dashboard'))       #  Must match route endpoint

        flash('Invalid email or password.', 'danger')

    return render_template('auth/login.html', form=form)

# Logout Route
@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
