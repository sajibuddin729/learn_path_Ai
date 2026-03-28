import json, re
from django.conf import settings

def generate_quiz(topic: str, step_title: str, step_description: str, count: int = 5) -> list:
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
    except:
        return _mock_quiz(topic, step_title, count)

    if not settings.OPENAI_API_KEY:
        return _mock_quiz(topic, step_title, count)

    prompt = f"""Create {count} multiple choice quiz questions for:
Topic: {topic}
Step: {step_title}
Content: {step_description[:500]}

Return ONLY valid JSON array:
[{{
  "question": "question text?",
  "option_a": "first option",
  "option_b": "second option",
  "option_c": "third option",
  "option_d": "fourth option",
  "correct_answer": "A|B|C|D",
  "explanation": "why this answer is correct",
  "difficulty": "easy|medium|hard"
}}]"""

    try:
        resp = settings.OPENAI_CLIENT.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role":"user","content":prompt}],
            temperature=0.7, max_tokens=2000
        )
        raw = resp.choices[0].message.content.strip()
        raw = re.sub(r'^```json\s*','',raw); raw = re.sub(r'\s*```$','',raw)
        return json.loads(raw)
    except Exception as e:
        print(f"Quiz gen error: {e}")
        return _mock_quiz(topic, step_title, count)

def generate_quiz_openai(topic, step_title, step_description, count=5):
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        if not settings.OPENAI_API_KEY:
            return _mock_quiz(topic, step_title, count)
        prompt = f"""Create {count} multiple choice questions for topic "{topic}", step "{step_title}".
Description: {step_description[:400]}

Return ONLY a JSON array with objects having: question, option_a, option_b, option_c, option_d, correct_answer (A/B/C/D), explanation, difficulty"""
        resp = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role":"user","content":prompt}],
            temperature=0.7, max_tokens=2000
        )
        raw = resp.choices[0].message.content.strip()
        raw = re.sub(r'^```json\s*','',raw); raw = re.sub(r'\s*```$','',raw)
        return json.loads(raw)
    except Exception as e:
        return _mock_quiz(topic, step_title, count)

def _mock_quiz(topic, step_title, count):
    return [
        {
            "question": f"What is the main purpose of {step_title}?",
            "option_a": "To organize code better",
            "option_b": "To make programs faster",
            "option_c": "To learn new syntax",
            "option_d": "All of the above",
            "correct_answer": "D",
            "explanation": f"{step_title} helps achieve all these goals in {topic}.",
            "difficulty": "easy"
        },
        {
            "question": f"Which approach is recommended when learning {topic}?",
            "option_a": "Memorize everything first",
            "option_b": "Practice with real examples",
            "option_c": "Skip the basics",
            "option_d": "Only read documentation",
            "correct_answer": "B",
            "explanation": "Hands-on practice is the most effective way to learn.",
            "difficulty": "easy"
        },
    ][:count]
