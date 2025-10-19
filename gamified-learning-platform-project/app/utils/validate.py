import openai
from flask import current_app

def validate_code_with_gpt(student_code, expected_output):
    """
    Validates the student's code using ChatGPT API.
    Returns (is_correct: bool, feedback: str)
    """

    # Load API key from Flask config
    openai.api_key = current_app.config['OPENAI_API_KEY']
    print("API Key used in validation:", openai.api_key)

    # Normalize task type
    task_type = expected_output.lower().strip()

    # Special prompt for calculator
    if task_type == "calculator":
        prompt = (
            "You are a Python code evaluator.\n\n"
            "Here is the student's code:\n"
            "```python\n"
            f"{student_code}\n"
            "```\n\n"
            "Test the code with these inputs:\n"
            "1. 5 + 3 → Expected: 8\n"
            "2. 10 - 4 → Expected: 6\n"
            "3. 7 * 6 → Expected: 42\n"
            "4. 20 / 4 → Expected: 5.0\n\n"
            "If all results are correct, reply ONLY with 'CORRECT'.\n"
            "Else, reply 'INCORRECT' and explain briefly."
        )

    # Special prompt for FizzBuzz
    elif task_type == "fizzbuzz":
        prompt = (
            "You are a Python code evaluator.\n\n"
            "Here is the student's code:\n"
            "```python\n"
            f"{student_code}\n"
            "```\n\n"
            "Check if the code prints numbers from 1 to 100 with FizzBuzz rules:\n"
            "- Multiples of 3 → Fizz\n"
            "- Multiples of 5 → Buzz\n"
            "- Multiples of both → FizzBuzz\n"
            "Each result on a new line.\n"
            "If implemented correctly, reply ONLY with 'CORRECT'.\n"
            "Else, reply 'INCORRECT' and explain briefly."
        )

    # Special prompt for Breakout game
    elif task_type == "breakout_game":
        prompt = (
            "You are a Python game evaluator.\n\n"
            "Here is the student's code:\n"
            "```python\n"
            f"{student_code}\n"
            "```\n\n"
            "Check if this is a functional Breakout game with:\n"
            "- Paddle controlled by arrow keys\n"
            "- Ball that bounces off paddle, bricks, walls\n"
            "- Bricks disappear when hit\n"
            "- Game ends if ball hits bottom\n\n"
            "If all features are present, reply ONLY with 'CORRECT'.\n"
            "Else, reply 'INCORRECT' and explain briefly."
        )

    # Special prompt for A* algorithm
    elif task_type == "a_star":
        prompt = (
            "You are a Python algorithm evaluator.\n\n"
            "Here is the student's code:\n"
            "```python\n"
            f"{student_code}\n"
            "```\n\n"
            "Test the a_star(grid, start, end) function on this:\n"
            "grid = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]\n"
            "start = (0, 0), end = (2, 2)\n"
            "Expected path (example): [(0,0), (0,1), (0,2), (1,2), (2,2)]\n\n"
            "If it correctly finds the shortest path or returns [] if no path, reply ONLY with 'CORRECT'.\n"
            "Else, reply 'INCORRECT' and explain briefly."
        )

    else:
        # Default: strict output match for general tasks (e.g., Hello World)
        prompt = (
            "You are a Python code evaluator.\n\n"
            "Here is the student's code:\n"
            "```python\n"
            f"{student_code}\n"
            "```\n\n"
            f"The expected printed output is:\n{expected_output}\n\n"
            "Simulate running this code. If the printed output exactly matches the expected output, reply ONLY with 'CORRECT'.\n"
            "If the output does NOT match exactly, reply 'INCORRECT' and briefly explain why."
        )

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful coding assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150,
            temperature=0
        )

        reply = response['choices'][0]['message']['content'].strip()
        print("GPT Response:", reply)

        if reply.upper().startswith("CORRECT"):
            return True, "Code is correct!"
        else:
            return False, reply

    except Exception as e:
        print("Validation Error:", str(e))
        return False, f"API Error: {str(e)}"
