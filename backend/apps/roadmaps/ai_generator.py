"""AI Roadmap Generator using OpenAI"""
import json
import re
from django.conf import settings

def get_openai_client():
    try:
        from openai import OpenAI
        return OpenAI(api_key=settings.OPENAI_API_KEY)
    except Exception:
        return None

def generate_roadmap_data(topic: str, level: str = 'complete') -> dict:
    """Generate a roadmap with 10-15 steps for any topic using GPT-4o-mini."""
    client = get_openai_client()
    if not client or not settings.OPENAI_API_KEY:
        return _fallback_roadmap(topic, level)

    steps_count = {
        'beginner': '8-10',
        'intermediate': '8-10',
        'advanced': '8-10',
        'complete': '12-15',
    }.get(level, '12-15')

    prompt = f"""Create a learning roadmap for "{topic}" with {steps_count} steps.

Return ONLY valid JSON:
{{
  "title": "Learn {topic}",
  "description": "Complete guide to {topic}",
  "estimated_hours": 40,
  "steps": [
    {{
      "order": 1,
      "title": "Step title",
      "description": "What this step covers",
      "difficulty": "easy",
      "estimated_minutes": 45,
      "objectives": ["Learn X", "Understand Y"],
      "key_concepts": ["concept1", "concept2"],
      "video_search_query": "{topic} step title tutorial",
      "prerequisites": [],
      "is_milestone": false,
      "tasks": [{{"title": "Practice", "description": "Do exercise", "difficulty": "easy", "hints": ["hint"], "order": 1}}]
    }}
  ]
}}

IMPORTANT:
- Create exactly {steps_count} steps
- Each step needs unique video_search_query for YouTube search
- video_search_query format: "{topic} [specific topic] tutorial"
- Return ONLY JSON, no markdown"""

    try:
        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You create learning roadmaps. Return ONLY valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000,
        )
        raw = response.choices[0].message.content.strip()
        # Clean markdown
        raw = re.sub(r'^```json\s*', '', raw)
        raw = re.sub(r'\s*```$', '', raw)
        raw = re.sub(r'^```\s*', '', raw)
        return json.loads(raw)
    except Exception as e:
        print(f"OpenAI error: {e}")
        return _fallback_roadmap(topic, level)

def _fallback_roadmap(topic: str, level: str) -> dict:
    """Fallback roadmap when OpenAI fails"""
    return {
        "title": f"Learn {topic}",
        "description": f"Step-by-step guide to mastering {topic}",
        "estimated_hours": 40,
        "steps": [
            {
                "order": 1,
                "title": f"Introduction to {topic}",
                "description": f"Get started with {topic} fundamentals.",
                "difficulty": "easy",
                "estimated_minutes": 60,
                "objectives": [f"Understand what {topic} is", "Set up your environment"],
                "key_concepts": ["fundamentals", "overview"],
                "video_search_query": f"{topic} introduction for beginners",
                "prerequisites": [],
                "is_milestone": False,
                "tasks": [{"title": "Research", "description": f"Learn about {topic}", "difficulty": "easy", "hints": [], "order": 1}]
            },
            {
                "order": 2,
                "title": f"Core Concepts of {topic}",
                "description": "Learn the essential building blocks.",
                "difficulty": "easy",
                "estimated_minutes": 90,
                "objectives": ["Master core concepts", "Practice with examples"],
                "key_concepts": ["basics", "fundamentals"],
                "video_search_query": f"{topic} basics tutorial",
                "prerequisites": [1],
                "is_milestone": False,
                "tasks": [{"title": "Practice", "description": "Complete exercises", "difficulty": "easy", "hints": [], "order": 1}]
            },
            {
                "order": 3,
                "title": f"Advanced {topic}",
                "description": "Take your skills to the next level.",
                "difficulty": "medium",
                "estimated_minutes": 120,
                "objectives": ["Apply advanced concepts", "Build projects"],
                "key_concepts": ["advanced", "projects"],
                "video_search_query": f"{topic} advanced tutorial",
                "prerequisites": [1, 2],
                "is_milestone": True,
                "tasks": [{"title": "Project", "description": f"Build a {topic} project", "difficulty": "medium", "hints": [], "order": 1}]
            },
        ]
    }
