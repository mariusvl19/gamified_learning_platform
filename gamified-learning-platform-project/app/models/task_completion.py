from app.extensions import db
from flask_login import current_user

class TaskCompletion(db.Model):
    __tablename__ = 'task_completion'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=False)
