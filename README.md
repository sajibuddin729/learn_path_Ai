<p align="center">
  <img src="frontend/images/logo.png" alt="LearnPath AI Logo" width="80" />
</p>

<h1 align="center">🎓 LearnPath AI</h1>

<p align="center">
  <strong>AI-Powered Personalized Learning Platform</strong><br>
  যেকোনো বিষয় শিখুন — Class 1 থেকে PhD পর্যন্ত — AI-generated roadmap, video lessons, quiz, এবং personal tutor সহ
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Django-5.0-092E20?logo=django" alt="Django" />
  <img src="https://img.shields.io/badge/DRF-3.15-red?logo=django" alt="DRF" />
  <img src="https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?logo=openai" alt="OpenAI" />
  <img src="https://img.shields.io/badge/YouTube-API_v3-FF0000?logo=youtube" alt="YouTube" />
  <img src="https://img.shields.io/badge/Frontend-Vanilla_JS-F7DF1E?logo=javascript" alt="JavaScript" />
  <img src="https://img.shields.io/badge/TailwindCSS-3.x-06B6D4?logo=tailwindcss" alt="Tailwind" />
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [Environment Variables](#-environment-variables)
- [API Endpoints](#-api-endpoints)
- [Database Models](#-database-models)
- [Frontend Pages](#-frontend-pages)
- [AI Features Deep Dive](#-ai-features-deep-dive)
- [Getting API Keys](#-getting-api-keys)
- [Admin Panel](#-admin-panel)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

**LearnPath AI** হলো একটি full-stack AI-powered learning platform যেখানে users যেকোনো topic সার্চ করতে পারে — এবং AI সেই topic এর জন্য একটি complete learning roadmap generate করে দেয়। প্রতিটি step-এ YouTube videos, AI-generated quizzes, study notes, এবং একটি context-aware AI tutor থাকে।

### কী কী শেখা যাবে?

| Category | Examples |
|----------|----------|
| 🎓 **Academic** | Class 1–12 Math, Physics, Chemistry, Biology, History |
| 💻 **Programming** | Python, JavaScript, React, Django, Flutter, Machine Learning |
| 🤖 **Robotics & IoT** | Arduino, Raspberry Pi, Embedded Systems |
| 🎨 **Arts & Design** | UI/UX Design, Graphic Design, Music Theory |
| 💼 **Business** | Marketing, Finance, Entrepreneurship |
| 🏥 **Medicine** | Anatomy, Pharmacology, Public Health |
| 🌐 **Languages** | IELTS, TOEFL, English, Bangla, Arabic |
| 📐 **Engineering** | Civil, Electrical, Mechanical, Software |
| 🎓 **Graduate/PhD** | Research Methodology, Data Science, AI/ML |

---

## ✨ Features

### 🤖 AI-Powered Learning
- **AI Roadmap Generation** — যেকোনো topic দিলে GPT-4o-mini complete step-by-step roadmap তৈরি করে
- **AI Chat Tutor** — প্রতিটি lesson-এ context-aware AI tutor যে real-time এ doubt solve করে
- **AI Study Notes** — একটি click-এ AI detailed study notes generate করে
- **AI Quiz Generation** — প্রতিটি step-এ MCQ quiz generate হয় explanation সহ
- **AI Concept Explanation** — যেকোনো concept সহজ/detailed ভাষায় explain করে
- **AI Doc Finder** — topic-এর official documentation URL খুঁজে দেয়

### 📺 Video Learning
- **YouTube Integration** — প্রতিটি step-এর জন্য relevant YouTube videos automatically fetch হয়
- **Multi-language Videos** — English, Bangla, Hindi, Urdu, Arabic ভিডিও support
- **Embedded Player** — videos সরাসরি platform-এ দেখা যায়
- **Quality Scoring** — views, likes অনুযায়ী best videos আগে দেখায়
- **30-day Cache** — API call কমাতে video results cache হয়

### 📊 Progress Tracking
- **Roadmap Enrollment** — যেকোনো roadmap-এ enroll করে progress track করুন
- **Step Completion** — প্রতিটি step mark as watched/completed করুন
- **Streak System** — consecutive দিন learning করলে streak বাড়ে
- **Dashboard** — overall progress, recent activity, এবং stats দেখুন
- **Daily Activity Log** — প্রতিদিন কত মিনিট পড়েছেন, কয়টি step শেষ করেছেন

### 👤 User System
- **Email-based Authentication** — email দিয়ে register/login (Token-based)
- **User Profile** — avatar, bio, preferred language, learning level
- **Daily Goal** — per day কত মিনিট পড়বেন set করুন
- **Session Management** — 30-day session cookie

### 🎨 Modern UI
- **3D Elements** — GLB models (laptop, brain, globe, book) দিয়ে interactive 3D experience
- **Responsive Design** — mobile, tablet, desktop সবখানে কাজ করে
- **Tailwind CSS** — utility-first CSS framework
- **Dark/Modern Theme** — premium look and feel

### ⚡ Smart Fallbacks
- **API key ছাড়াও কাজ করে** — AI features না থাকলে fallback content দেখায়
- **Seed Data** — 60+ topics pre-loaded আসে categories সহ

---

## ⚙️ How It Works

```
┌──────────────┐     API Calls      ┌──────────────────┐
│              │ ◄─────────────────► │                  │
│   Frontend   │   JSON Responses   │   Django Backend  │
│  (Port 8080) │                    │   (Port 8000)     │
│              │                    │                   │
│  HTML + JS   │                    │  REST API + Auth  │
│  Tailwind    │                    │  SQLite / Postgres│
│  3D Models   │                    │                   │
└──────────────┘                    └────────┬──────────┘
                                             │
                                    ┌────────┴──────────┐
                                    │                   │
                              ┌─────▼─────┐      ┌─────▼─────┐
                              │  OpenAI   │      │ YouTube   │
                              │  GPT-4o   │      │ Data API  │
                              │  mini     │      │ v3        │
                              └───────────┘      └───────────┘
```

### User Flow:
1. **User searches** a topic (e.g., "Python Programming")
2. **Backend** checks if roadmap exists → if not, **OpenAI generates** one
3. Roadmap is saved with steps, objectives, key concepts, practice tasks
4. User **enrolls** in the roadmap → progress tracking starts
5. For each step:
   - 📺 **YouTube API** fetches relevant videos
   - 🤖 **AI tutor** answers questions in context
   - 📝 **AI generates** study notes
   - ✅ **AI generates** MCQ quiz
6. User marks steps as complete → **streak** and **progress** update
7. **Dashboard** shows overall learning analytics

---

## 🛠 Tech Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.10+ | Runtime |
| Django | 5.0.6 | Web Framework |
| Django REST Framework | 3.15.2 | REST API |
| OpenAI SDK | 1.35 | AI Features (GPT-4o-mini) |
| Requests | 2.32 | YouTube API calls |
| Pillow | 10.4 | Image handling (avatars) |
| django-cors-headers | 4.4 | Cross-origin support |
| django-filter | 24.2 | API filtering/search |
| python-dotenv | 1.0 | Environment variables |
| Gunicorn | 22.0 | Production WSGI server |
| psycopg2-binary | 2.9 | PostgreSQL (production) |

### Frontend
| Technology | Purpose |
|------------|---------|
| HTML5 | Structure |
| Vanilla JavaScript | Logic & API calls |
| Tailwind CSS | Styling |
| Three.js / model-viewer | 3D GLB model rendering |
| Fetch API | Backend communication |

### External APIs
| API | Purpose | Cost |
|-----|---------|------|
| OpenAI GPT-4o-mini | Roadmap generation, chat, quiz, notes | ~$0.002/roadmap |
| YouTube Data API v3 | Video search & embedding | Free (10,000 units/day) |

---

## 📁 Project Structure

```
learnpath-ai-fullstack/
├── .gitignore                 ← Git ignore rules
├── start.sh                   ← One-command startup script
├── README.md                  ← This file
├── PROJECT_STRUCTURE.md       ← Quick structure overview
├── SETUP.md                   ← Detailed setup guide
│
├── backend/
│   ├── .env                   ← 🔒 Real secrets (git-ignored)
│   ├── .env.example           ← Template for environment variables
│   ├── manage.py              ← Django management
│   ├── requirements.txt       ← Python dependencies
│   ├── db.sqlite3             ← SQLite database (git-ignored)
│   │
│   ├── learnpath/             ← Django project config
│   │   ├── settings.py        ← All config reads from .env
│   │   ├── urls.py            ← Root URL routing
│   │   └── wsgi.py            ← WSGI application
│   │
│   └── apps/
│       ├── users/             ← Authentication & user profiles
│       ├── topics/            ← Categories & topics (60+ pre-loaded)
│       ├── roadmaps/          ← AI-generated learning roadmaps
│       ├── videos/            ← YouTube video integration
│       ├── progress/          ← Progress tracking & streaks
│       ├── quizzes/           ← AI-generated quizzes
│       └── ai_assistant/      ← AI chat, notes, explanations
│
└── frontend/
    ├── index.html             ← Homepage (hero, search, categories)
    ├── pages/
    │   ├── roadmap.html       ← Roadmap viewer page
    │   ├── dashboard.html     ← User dashboard & analytics
    │   ├── library.html       ← My learning library
    │   ├── privacy.html       ← Privacy policy
    │   └── terms.html         ← Terms of service
    ├── js/
    │   └── api.js             ← API client (auto-detects environment)
    ├── styles/                ← CSS files
    └── images/                ← Logo, favicon, 3D models (.glb)
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10+
- pip

### Quick Start (One Command)
```bash
git clone https://github.com/your-username/learnpath-ai-fullstack.git
cd learnpath-ai-fullstack
bash start.sh
```

`start.sh` automatically:
1. Creates `.env` from `.env.example` (if not exists)
2. Runs database migrations
3. Seeds 60+ topics
4. Starts Django backend on `http://127.0.0.1:8000`
5. Starts frontend server on `http://127.0.0.1:8080`

### Manual Setup

#### 1. Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Edit with your API keys
python manage.py migrate
python manage.py seed_data      # Loads 60+ topics
python manage.py createsuperuser  # Optional: for admin panel
python manage.py runserver
```

#### 2. Frontend
```bash
cd frontend
python -m http.server 8080
```

Open: **http://127.0.0.1:8080**

---

## 🔐 Environment Variables

All sensitive config is in `backend/.env` (git-ignored). Template: `backend/.env.example`

```env
# Django Settings
SECRET_KEY=your-django-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (SQLite by default)
# DATABASE_URL=postgres://user:pass@localhost:5432/learnpath

# OpenAI API (Required for AI features)
OPENAI_API_KEY=sk-your-openai-api-key-here

# YouTube Data API v3 (Required for video suggestions)
YOUTUBE_API_KEY=your-youtube-api-key-here

# CORS (Frontend URL)
CORS_ALLOWED_ORIGINS=http://localhost:8080,http://127.0.0.1:8080
```

> **Note:** `.env` change করলে শুধু ওই file-ই edit করুন — `settings.py` automatically `os.getenv()` দিয়ে সব পড়ে। আর কোথাও change করতে হবে না।

---

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/auth/register/` | Register new user (email, username, password) |
| `POST` | `/api/auth/login/` | Login → returns auth token |
| `POST` | `/api/auth/logout/` | Logout (invalidate token) |

### Topics
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/topics/categories/` | All topic categories with icons |
| `GET` | `/api/topics/trending/` | Trending topics |
| `GET` | `/api/topics/search/?q=python&level=any` | Search topics by name/tag |

### Roadmaps
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/roadmaps/generate/` | Generate AI roadmap for a topic |
| `GET` | `/api/roadmaps/{slug}/` | Get roadmap with all steps |
| `GET` | `/api/roadmaps/step/{id}/` | Get single step details |

### Videos
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/videos/step/{step_id}/` | Get videos for a roadmap step |
| `GET` | `/api/videos/search/?q=react` | Search videos by query |

### Progress
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/progress/dashboard/` | User's learning dashboard |
| `POST` | `/api/progress/enroll/` | Enroll in a roadmap |
| `POST` | `/api/progress/mark-step/` | Mark step as watched/completed |
| `GET` | `/api/progress/roadmap/{id}/` | Progress for a specific roadmap |

### Quizzes
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/quizzes/step/{step_id}/` | Get quiz questions for a step |
| `POST` | `/api/quizzes/step/{step_id}/submit/` | Submit quiz answers |

### AI Assistant
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/ai/chat/` | Chat with context-aware AI tutor |
| `POST` | `/api/ai/notes/` | Generate study notes for a step |
| `POST` | `/api/ai/explain/` | Explain a concept (simple/detailed) |
| `GET` | `/api/ai/doc-url/?topic=react` | Find official documentation URL |

---

## 🗄 Database Models

### `users.User`
Custom user model extending Django's `AbstractUser`:
- Email-based authentication (`USERNAME_FIELD = 'email'`)
- Avatar, bio, preferred language, learning level
- Daily goal (minutes), streak tracking, last active date

### `topics.Category` & `topics.Topic`
- **Category**: Top-level groups (Academic, Technology, Arts, etc.) with icon & color
- **Topic**: Individual subjects with level (Elementary → PhD), tags, learner count
- **TopicSuggestion**: User-submitted topic requests

### `roadmaps.Roadmap` & `roadmaps.RoadmapStep`
- **Roadmap**: AI-generated learning path with title, description, estimated hours
- **RoadmapStep**: Individual steps with difficulty, objectives, key concepts, prerequisites
- **PracticeTask**: Hands-on tasks with hints and solution outlines

### `videos.VideoResource`
- YouTube video metadata: title, channel, duration, thumbnail, language
- Quality scoring based on views/likes
- 30-day cache system (`VideoCache`) to minimize API calls
- `LessonExplanation`: Cached AI/Wikipedia explanations

### `progress.UserRoadmap` & `progress.StepProgress`
- **UserRoadmap**: User's enrolled roadmaps with completion tracking
- **StepProgress**: Per-step watched/completed status, time spent, notes
- **DailyActivity**: Daily learning metrics (minutes, steps, videos)

### `quizzes.Quiz` & `quizzes.QuizAttempt`
- **Quiz**: MCQ questions (4 options) with correct answer and explanation
- **QuizAttempt**: User's quiz results with score and answer history

---

## 🖥 Frontend Pages

| Page | File | Description |
|------|------|-------------|
| **Homepage** | `index.html` | Hero section with 3D models, topic search, categories, trending topics |
| **Roadmap** | `pages/roadmap.html` | Step-by-step roadmap viewer, AI chat, videos, quiz |
| **Dashboard** | `pages/dashboard.html` | User progress analytics, enrolled roadmaps, streaks |
| **Library** | `pages/library.html` | My saved/enrolled learning paths |
| **Privacy** | `pages/privacy.html` | Privacy policy |
| **Terms** | `pages/terms.html` | Terms of service |

---

## 🤖 AI Features Deep Dive

### Roadmap Generation
```
User Input: "Python Programming"
     ↓
OpenAI GPT-4o-mini generates:
     ↓
├── Step 1: Introduction to Python (Easy, 30 min)
│   ├── Objectives: [Install Python, Write first program]
│   ├── Key Concepts: [Variables, Print, Comments]
│   └── Practice Tasks: [Hello World, Calculator]
├── Step 2: Data Types & Variables (Easy, 45 min)
├── Step 3: Control Flow (Medium, 60 min)
│   └── [... 15-20 steps total ...]
└── Step N: Final Project (Hard, 120 min)
```

### AI Chat Tutor
- **Context-aware**: knows which topic and step the user is on
- **Conversation memory**: last 10 messages stored per session
- **Concise responses**: max 150 words, with code examples
- **Teaching style**: gives hints, not full answers

### AI Study Notes
Generates structured markdown notes with:
- Summary, Key Concepts, Examples (with code), Remember section

### AI Quiz
- 4-option MCQ questions per step
- Each question includes detailed explanation
- Difficulty levels: easy, medium, hard
- Attempt tracking with score history

---

## 🔑 Getting API Keys

### OpenAI API Key
1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create a new secret key
3. Add to `.env`: `OPENAI_API_KEY=sk-...`
4. **Cost**: ~$0.002 per roadmap generation (GPT-4o-mini is very affordable)

### YouTube Data API v3
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a new project
3. Enable **YouTube Data API v3**
4. Create an API Key in **Credentials**
5. Add to `.env`: `YOUTUBE_API_KEY=AIza...`
6. **Free tier**: 10,000 units/day (sufficient for development)

> **Note:** Platform API key ছাড়াও কাজ করে — AI features fallback content দেখাবে।

---

## 🔧 Admin Panel

Django Admin Panel: **http://127.0.0.1:8000/admin/**

```bash
python manage.py createsuperuser
```

Admin panel থেকে manage করতে পারবেন:
- Users & profiles
- Categories & topics
- Roadmaps & steps
- Video resources
- Quiz questions
- Chat sessions
- Progress data

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/amazing-feature`
3. Copy environment template: `cp backend/.env.example backend/.env`
4. Make your changes
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

<p align="center">
  Built with ❤️ by <strong>Sajib Uddin</strong>
</p>
