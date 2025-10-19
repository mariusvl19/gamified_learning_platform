from app.extensions import db

class Task(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    difficulty = db.Column(db.String(50), nullable=False)
    xp_reward = db.Column(db.Integer, nullable=False, default=10) 
    expected_output = db.Column(db.String(100))  # Need to add this for code validation 
