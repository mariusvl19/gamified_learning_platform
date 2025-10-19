from app import create_app
from app.extensions import db
from app.models.task import Task

app = create_app()

with app.app_context():
    tasks_data = [
        ("Print Hello World", "Create a Python program that prints 'Hello World'", "Easy", 10),
        ("Sum Two Numbers", "Write a function that returns the sum of two numbers", "Easy", 10),
        ("String Reverser", "Reverse a given string input", "Easy", 10),
        ("Palindrome Checker", "Check if a string is a palindrome", "Medium", 20),
        ("FizzBuzz", "Write a program that prints numbers 1 to 100 with Fizz/Buzz rules", "Medium", 20),
        ("Simple Calculator", "Create a CLI calculator that handles +, -, *, /", "Hard", 30)
    ]

    for title, desc, diff, xp in tasks_data:
        existing = Task.query.filter_by(title=title).first()
        if not existing:
            new_task = Task(title=title, description=desc, difficulty=diff, xp_reward=xp)
            db.session.add(new_task)

    db.session.commit()
    print("Tasks seeded without duplication.")
