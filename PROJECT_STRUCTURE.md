# LearnPath AI — Full Stack Project

## Stack
- **Backend**: Django 5 + Django REST Framework + SQLite (dev) / PostgreSQL (prod)
- **AI**: OpenAI API (GPT-4o) for roadmap generation, chat, quiz, notes
- **Frontend**: Pure HTML + Tailwind CSS + Vanilla JS (HTMX for dynamic updates)
- **Video**: YouTube Data API v3 (embedded + external links)

## Project Structure
```
learnpath/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── learnpath/           ← Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   └── apps/
│       ├── users/           ← Auth, profiles, sessions
│       ├── topics/          ← Subject categories (Class 1-PhD, Dev, Robotics...)
│       ├── roadmaps/        ← AI-generated roadmaps & steps
│       ├── videos/          ← YouTube resource suggestions
│       ├── progress/        ← User progress tracking
│       ├── quizzes/         ← Step quizzes
│       └── ai_assistant/    ← AI chat, notes, explanations
└── frontend/
    ├── index.html           ← Homepage
    ├── roadmap.html         ← Roadmap page
    ├── lesson.html          ← Lesson page
    ├── dashboard.html       ← User dashboard
    ├── styles/
    │   └── main.css
    └── js/
        ├── api.js           ← API client
        ├── roadmap.js
        ├── lesson.js
        ├── dashboard.js
        └── chat.js

## Setup
1. cd backend && pip install -r requirements.txt
2. cp .env.example .env  (fill OPENAI_API_KEY, YOUTUBE_API_KEY)
3. python manage.py migrate
4. python manage.py createsuperuser
5. python manage.py runserver
6. Open frontend/index.html in browser (or serve with: python -m http.server 8080 in frontend/)
```
