# LearnPath AI — Complete Setup Guide

## Prerequisites
- Python 3.10+
- pip

## 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
```

### Edit .env with your keys:
```
SECRET_KEY=django-insecure-change-this-to-something-random
OPENAI_API_KEY=sk-your-openai-api-key-here      ← get from platform.openai.com
YOUTUBE_API_KEY=your-youtube-api-key-here        ← get from console.cloud.google.com
```

### Run migrations and seed data:
```bash
python manage.py migrate
python manage.py seed_data        ← loads 60+ topics across all categories
python manage.py createsuperuser  ← optional, for /admin panel
```

### Start server:
```bash
python manage.py runserver
```
Backend runs at: http://127.0.0.1:8000

## 2. Frontend Setup

Open a new terminal:
```bash
cd frontend
python -m http.server 8080
```
Frontend runs at: http://127.0.0.1:8080

Or just open `frontend/index.html` directly in browser.

## 3. Getting API Keys

### OpenAI API Key (for AI roadmaps, chat, quiz, notes)
1. Go to https://platform.openai.com/api-keys
2. Create a new key
3. Add to .env: OPENAI_API_KEY=sk-...
4. Cost: ~$0.002 per roadmap generation (very cheap)

### YouTube Data API v3 (for video search)
1. Go to https://console.cloud.google.com
2. Create a project → Enable "YouTube Data API v3"
3. Create API Key
4. Add to .env: YOUTUBE_API_KEY=AIza...
5. Free tier: 10,000 units/day (plenty for development)

## 4. API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| POST | /api/auth/register/ | Register new user |
| POST | /api/auth/login/ | Login |
| POST | /api/roadmaps/generate/ | Generate AI roadmap |
| GET | /api/roadmaps/{slug}/ | Get roadmap |
| GET | /api/videos/step/{id}/ | Get videos for step |
| GET | /api/topics/trending/ | Trending topics |
| GET | /api/topics/search/?q=python | Search topics |
| POST | /api/progress/mark-step/ | Mark step done |
| POST | /api/ai/chat/ | Chat with AI tutor |
| POST | /api/ai/notes/ | Generate notes |
| GET | /api/quizzes/step/{id}/ | Get quiz for step |
| POST | /api/quizzes/step/{id}/submit/ | Submit quiz |
| GET | /api/progress/dashboard/ | User dashboard |

## 5. Features

✅ Works without API keys (fallback data shown)
✅ Class 1 to PhD — any academic subject
✅ All programming languages and frameworks
✅ Robotics, IoT, Embedded Systems
✅ Arts, Music, Design, Marketing
✅ Business, Finance, Medicine
✅ Language learning (IELTS, TOEFL, etc.)
✅ AI roadmap generation (GPT-4o-mini)
✅ YouTube video embedding
✅ AI chat tutor (context-aware per step)
✅ AI quiz generation
✅ AI notes generation
✅ Progress tracking with streaks
✅ User authentication
✅ Multi-language support

## 6. Admin Panel

Go to http://127.0.0.1:8000/admin/
Use your superuser credentials to manage topics, roadmaps, etc.
