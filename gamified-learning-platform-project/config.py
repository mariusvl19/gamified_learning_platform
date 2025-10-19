import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'gaming'
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    # allow tests (and other envs) to override the DB via env var
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'SQLALCHEMY_DATABASE_URI',
        'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'app.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Optional: honor testing flags from env (pytest sets these)
    TESTING = os.getenv('TESTING', '0') in ('1', 'true', 'True')
    WTF_CSRF_ENABLED = os.getenv('WTF_CSRF_ENABLED', '1') not in ('0', 'false', 'False')

    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY') or 'your-default-api-key'  
