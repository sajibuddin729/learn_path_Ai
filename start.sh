#!/bin/bash
echo "🚀 Starting LearnPath AI..."
cd backend
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "⚠️  Created .env — please add your OPENAI_API_KEY and YOUTUBE_API_KEY!"
fi
python manage.py migrate --run-syncdb 2>/dev/null
python manage.py seed_data 2>/dev/null
python manage.py runserver &
echo "✅ Backend running at http://127.0.0.1:8000"
cd ../frontend
python -m http.server 8080 &
echo "✅ Frontend running at http://127.0.0.1:8080"
echo ""
echo "Open: http://127.0.0.1:8080"
echo "Admin: http://127.0.0.1:8000/admin"
echo ""
echo "Press Ctrl+C to stop"
wait
