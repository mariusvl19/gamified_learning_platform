import os
from flask import redirect, url_for
from app import create_app
from dotenv import load_dotenv

# Load .env
load_dotenv()

# Force assign key manually as a fallback
real_key = os.getenv("OPENAI_API_KEY")
if not real_key or "your_real_key_here" in real_key:
    print("❌ .env key not loaded properly!")
else:
    print("✅ .env key loaded:", real_key)

app = create_app()

@app.route('/')
def index():
    return redirect(url_for('auth.login'))

if __name__ == '__main__':
    app.run(debug=True)
