# 🎮 Gamified Learning Platform

A fully functional gamified learning platform designed to enhance student engagement through XP, badges, levels, and a competitive leaderboard. Built as part of my MSc Software Engineering final project, this system demonstrates how gamification can significantly improve learning motivation. It also showcases a wide range of full-stack skills, clean UI/UX design, and robust application logic.

---

## 🚀 Key Features

### 🧑‍🎓 Student Portal
- Secure registration and login (Flask-Login)
- Engaging **XP Progress Bar**, animated **level-up feedback**, and dynamic **badge assignment** (🥉/🥈/🥇)
- Filter tasks by **difficulty** (Easy / Medium / Hard)
- View and solve coding tasks in Python with gamified rewards
- Fully styled dashboard with animations, iconography, and XP gains

### 🧑‍💻 Admin Portal
- Role-based access for administrators
- Add, edit, and delete coding tasks with XP values and difficulty levels
- View a stylised **Admin Dashboard** with task management tools
- Clean, developer-themed interface with custom backgrounds and layout

### 📊 Analytics Dashboard
- **Bar Chart:** XP per student
- **Bar Chart:** Tasks completed per student
- **Donut Chart:** Badge distribution (Gold, Silver, Bronze)
- Interactive Chart.js visuals integrated seamlessly with the admin portal

### 🏆 Leaderboard
- Global leaderboard ranking students by XP
- Displays username, level, XP progress bar, and badge
- Live updates after task completion to reflect latest stats

### 🎨 Visual Design & Gamification
- Terminal-style **dark themes**, animated buttons, glowing progress bars
- Responsive layout for both student and admin views
- Custom illustrations and gamified backgrounds (dice, code, tech gear, etc.)
- Flash animations for level-up and badge changes to give instant feedback

---

## 🛠 Tech Stack

- **Backend:** Python, Flask, SQLAlchemy
- **Frontend:** Bootstrap 5, Jinja2, JavaScript, Chart.js
- **Database:** SQLite (development) – ready for PostgreSQL/MySQL upgrades
- **Authentication:** Flask-Login, hashed passwords
- **Dev Tools:** Flask-Migrate, Jupyter (debugging), VSCode

---

## ⚙️ Setup Instructions

### 1. Clone the repo & install dependencies
```bash
python -m venv venv
venv/Scripts/activate  # On Windows
pip install -r requirements.txt
```

### 2. Run database migrations
```bash
flask db upgrade
```

### 3. Start the app
```bash
python run.py
```

### ✅ Ready to test
- Log in as admin (preloaded user in DB)
- Or register a student and start completing tasks to earn XP and level up!

---

## 📈 Future Enhancements
- Student profile page with XP history and completed tasks
- REST API for mobile clients
- Task hints and solutions
- XP rewards for streaks / daily logins
- Avatar customisation and achievements
- Add a chatbot

---

## 👨‍💻 Author

Built with 💻, 🎮, and a lot of ☕ by  
**Marius Catalin Vlad**  
MSc Software Engineering – University of Bolton / Greater Manchester

> “Learning can be fun — when designed like a game.”
