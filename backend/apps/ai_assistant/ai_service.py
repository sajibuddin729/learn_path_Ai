"""AI Assistant — context-aware tutor"""
from django.conf import settings


class AIService:
    """AI Service class for resource fetching integration"""
    
    def __init__(self):
        self.api_key = getattr(settings, 'OPENAI_API_KEY', None)
        self.model = getattr(settings, 'OPENAI_MODEL', 'gpt-4o-mini')
    
    def explain_concept(self, concept: str, simple: bool = False) -> str:
        """Explain a concept, optionally in simple terms"""
        if not self.api_key:
            return f"**{concept}** — Configure OpenAI API key for detailed explanations."
        
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.api_key)
            
            if simple:
                prompt = f"Explain '{concept}' like you're teaching a 10-year-old. Use simple words, fun examples, and analogies. Keep it under 150 words."
            else:
                prompt = f"Explain '{concept}' clearly for a learner. Include key concepts, practical applications, and a short example if applicable. Keep it under 250 words."
            
            resp = client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=400,
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"Could not generate explanation: {e}"


def chat_with_tutor(messages: list, topic: str, step_title: str, step_desc: str = '') -> str:
    """Chat with AI tutor, context-aware about current lesson"""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
    except:
        return "AI tutor is not configured. Please set OPENAI_API_KEY in .env file."

    if not settings.OPENAI_API_KEY:
        return _smart_fallback(messages[-1].get('content','') if messages else '', topic, step_title)

    system = f"""You are LearnPath AI — a concise, expert learning assistant.

Context: Topic={topic}, Step={step_title}

Rules:
- Be brief and direct (max 150 words)
- Use simple language with examples
- Show code when relevant
- Give hints, not full answers"""

    openai_messages = [{"role": "system", "content": system}] + messages

    try:
        resp = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=openai_messages,
            temperature=0.7,
            max_tokens=300,  # Reduced for faster responses
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Sorry, I'm having trouble connecting. Error: {str(e)}"

def generate_notes(topic: str, step_title: str, step_desc: str) -> str:
    """Generate study notes for a step"""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        if not settings.OPENAI_API_KEY:
            return _fallback_notes(topic, step_title)
        resp = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role":"user","content":f"""Create clear study notes for:
Topic: {topic}
Step: {step_title}
Content: {step_desc}

Format as markdown with:
## Summary
## Key Concepts
## Examples (with code if applicable)
## Remember
Keep it concise and memorable."""}],
            temperature=0.6, max_tokens=800
        )
        return resp.choices[0].message.content
    except:
        return _fallback_notes(topic, step_title)

def generate_explanation(topic: str, concept: str, level: str = 'simple') -> str:
    """Explain a concept at specified level"""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        if not settings.OPENAI_API_KEY:
            return f"**{concept}** is an important part of {topic}. Please configure OpenAI API key for detailed AI explanations."
        style = "Explain like I'm 10 years old, use very simple language and fun analogies." if level == 'simple' else "Give a detailed technical explanation with examples."
        resp = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role":"user","content":f"{style}\n\nExplain: {concept} (in context of {topic})"}],
            temperature=0.7, max_tokens=400
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Could not generate explanation: {e}"

def get_official_doc_url(topic: str) -> str:
    """Find the most relevant authoritative documentation URL for a topic using AI"""
    try:
        from openai import OpenAI
        if not settings.OPENAI_API_KEY:
            return f"https://www.google.com/search?q={topic}+official+documentation"
        
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        
        prompt = f"""Find the most authoritative official documentation URL for: '{topic}'.
Prioritize:
1. Official project homepages (e.g., react.dev, nodejs.org, fastapi.tiangolo.com).
2. Industry-standard documentation (MDN for web technologies, web.dev for UI/UX/Performance).
3. Primary learning resources for standard subjects (e.g., Khan Academy for Algorithms).

Avoid: Blogs, consultancies (no NN Group), or marketing sites.
Return ONLY the absolute URL, nothing else."""
        
        resp = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0, max_tokens=100
        )
        url = resp.choices[0].message.content.strip()
        if not url.startswith('http'):
            return f"https://www.google.com/search?q={topic}+official+documentation"
        return url
    except:
        return f"https://www.google.com/search?q={topic}+official+documentation"

def _smart_fallback(question: str, topic: str, step: str) -> str:
    q = question.lower()
    if any(w in q for w in ['what is','what are','define','explain']):
        return f"**{step}** is a key concept in {topic}. To get detailed AI explanations, please configure your OpenAI API key in the .env file. Meanwhile, check the step description and recommended videos!"
    if any(w in q for w in ['how to','how do','how can']):
        return f"Great question about {topic}! For step-by-step guidance, watch the recommended videos for this lesson. Configure OpenAI API key for personalized AI answers."
    if any(w in q for w in ['example','show me','demonstrate']):
        return f"Examples for {step} are shown in the recommended videos. Add your OpenAI API key for inline code examples!"
    return f"I'm your AI tutor for {topic} — {step}. Configure your OpenAI API key in .env to unlock full AI assistance!"

def _fallback_notes(topic, step_title):
    return f"""## {step_title} — Study Notes

## Summary
This step covers the fundamentals of {step_title} in {topic}.

## Key Concepts
- Core definitions and terminology
- Practical applications
- Common patterns and best practices

## Remember
- Practice regularly with the given exercises
- Watch all recommended videos
- Complete practice tasks before moving to next step

*Configure OpenAI API key for AI-generated personalized notes.*"""
