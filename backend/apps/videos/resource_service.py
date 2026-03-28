"""
External Resource Fetching Service
- YouTube API with smart filtering
- Wikipedia API for explanations
- Open Education Resources (Khan Academy, MIT, etc.)
"""
import requests
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models import VideoResource, VideoCache, LessonExplanation
from .youtube_service import search_videos


# Educational channel whitelist for quality filtering
TRUSTED_CHANNELS = [
    'freeCodeCamp.org', 'Programming with Mosh', 'Traversy Media',
    'The Coding Train', 'Corey Schafer', 'Academind', 'Web Dev Simplified',
    'Khan Academy', 'MIT OpenCourseWare', '3Blue1Brown', 'Fireship',
    'Tech With Tim', 'Telusko', 'Code With Harry', 'CrashCourse',
    'Professor Leonard', 'The Organic Chemistry Tutor', 'Dr. Trefor Bazett',
    'Eddie Woo', 'PatrickJMT', 'NancyPi', 'blackpenredpen', 'Professor Dave Explains',
]


def get_lesson_videos(lesson_title: str, topic_slug: str, level: str = 'beginner', max_results: int = 5) -> list:
    """
    Get cached videos or fetch new ones from YouTube
    Smart filtering: views > 10k, duration > 5min
    """
    # Check cache first
    cache_key = f"{lesson_title}_{topic_slug}_{level}"
    try:
        cache = VideoCache.objects.get(search_query=cache_key, topic_slug=topic_slug)
        if not cache.is_expired():
            # Return cached videos
            videos = VideoResource.objects.filter(youtube_id__in=cache.video_ids)
            if videos.exists():
                return list(videos.values(
                    'youtube_id', 'youtube_url', 'embed_url', 'title',
                    'channel_name', 'duration_seconds', 'thumbnail_url',
                    'view_count', 'quality_score', 'difficulty'
                ))
    except VideoCache.DoesNotExist:
        pass

    # Fetch from YouTube
    search_query = f"{lesson_title} {level} tutorial"
    raw_videos = search_videos(search_query, max_results=max_results * 2)  # Fetch more for filtering
    
    # Smart filtering
    filtered_videos = []
    for video in raw_videos:
        # Filter: views > 10k, duration > 5 min (300 sec)
        if video['view_count'] >= 10000 and video['duration_seconds'] >= 300:
            # Boost quality score for trusted channels
            if video['channel_name'] in TRUSTED_CHANNELS:
                video['quality_score'] = min(10, video['quality_score'] + 2)
            filtered_videos.append(video)
    
    # Sort by quality and take top results
    filtered_videos.sort(key=lambda x: x['quality_score'], reverse=True)
    filtered_videos = filtered_videos[:max_results]
    
    # If no good videos found, return unfiltered results
    if not filtered_videos:
        filtered_videos = raw_videos[:max_results]
    
    # Save to database
    video_ids = []
    for video_data in filtered_videos:
        video, _ = VideoResource.objects.update_or_create(
            youtube_id=video_data['youtube_id'],
            defaults={
                'lesson_title': lesson_title,
                'topic_slug': topic_slug,
                'youtube_url': video_data['youtube_url'],
                'embed_url': video_data['embed_url'],
                'title': video_data['title'],
                'channel_name': video_data['channel_name'],
                'duration_seconds': video_data['duration_seconds'],
                'thumbnail_url': video_data.get('thumbnail_url', ''),
                'view_count': video_data['view_count'],
                'quality_score': video_data['quality_score'],
                'difficulty': level,
            }
        )
        video_ids.append(video_data['youtube_id'])
    
    # Update cache
    VideoCache.objects.update_or_create(
        search_query=cache_key,
        topic_slug=topic_slug,
        defaults={
            'lesson_title': lesson_title,
            'video_ids': video_ids,
            'expires_at': timezone.now() + timedelta(days=30),
        }
    )
    
    return filtered_videos


def get_wikipedia_summary(topic: str) -> dict:
    """
    Fetch explanation from Wikipedia API
    https://en.wikipedia.org/api/rest_v1/page/summary/{topic}
    """
    try:
        # Clean up topic for URL
        search_term = topic.replace(' ', '_').replace('-', '_')
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{search_term}"
        
        resp = requests.get(url, timeout=10, headers={
            'User-Agent': 'LearnPathAI/1.0 (Educational Platform)'
        })
        
        if resp.status_code == 200:
            data = resp.json()
            return {
                'title': data.get('title', topic),
                'summary': data.get('extract', ''),
                'description': data.get('description', ''),
                'thumbnail': data.get('thumbnail', {}).get('source', ''),
                'url': data.get('content_urls', {}).get('desktop', {}).get('page', ''),
            }
        
        # Try search API if direct lookup fails
        search_url = f"https://en.wikipedia.org/w/api.php"
        params = {
            'action': 'query',
            'format': 'json',
            'list': 'search',
            'srsearch': topic,
            'srlimit': 1,
        }
        resp = requests.get(search_url, params=params, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            results = data.get('query', {}).get('search', [])
            if results:
                # Get the first result's page
                page_title = results[0]['title'].replace(' ', '_')
                return get_wikipedia_summary(page_title)
        
        return {'title': topic, 'summary': '', 'description': '', 'url': ''}
    except Exception as e:
        print(f"Wikipedia API error: {e}")
        return {'title': topic, 'summary': '', 'description': '', 'url': ''}


def get_open_education_links(topic: str, lesson_title: str = '') -> list:
    """
    Get links to open education resources
    - Khan Academy
    - MIT OpenCourseWare
    - OpenStax
    - CK-12
    """
    search_term = lesson_title or topic
    clean_term = search_term.lower().replace(' ', '+')
    
    resources = [
        {
            'name': 'Khan Academy',
            'icon': '🎓',
            'url': f"https://www.khanacademy.org/search?search_again=1&page_search_query={clean_term}",
            'type': 'video',
        },
        {
            'name': 'MIT OpenCourseWare',
            'icon': '🏛️',
            'url': f"https://ocw.mit.edu/search/?q={clean_term}",
            'type': 'course',
        },
        {
            'name': 'OpenStax',
            'icon': '📚',
            'url': f"https://openstax.org/search?q={clean_term}",
            'type': 'textbook',
        },
        {
            'name': 'W3Schools',
            'icon': '💻',
            'url': f"https://www.w3schools.com/search/search.php?q={clean_term}",
            'type': 'tutorial',
        },
        {
            'name': 'MDN Web Docs',
            'icon': '🔧',
            'url': f"https://developer.mozilla.org/en-US/search?q={clean_term}",
            'type': 'documentation',
        },
        {
            'name': 'freeCodeCamp',
            'icon': '⚡',
            'url': f"https://www.freecodecamp.org/news/search/?query={clean_term}",
            'type': 'article',
        },
    ]
    
    return resources


def get_lesson_explanation(lesson_title: str, topic_slug: str, use_ai: bool = True) -> dict:
    """
    Get or generate explanation for a lesson
    1. Check cache
    2. Fetch from Wikipedia
    3. Generate with AI if enabled
    """
    # Check cache
    try:
        cached = LessonExplanation.objects.get(
            lesson_title=lesson_title,
            topic_slug=topic_slug
        )
        # Return if fresh (less than 30 days old)
        if cached.updated_at > timezone.now() - timedelta(days=30):
            return {
                'wikipedia_summary': cached.wikipedia_summary,
                'ai_explanation': cached.ai_explanation,
                'ai_simple_explanation': cached.ai_simple_explanation,
                'related_concepts': cached.related_concepts,
                'external_links': cached.external_links,
            }
    except LessonExplanation.DoesNotExist:
        cached = None
    
    # Fetch Wikipedia
    wiki = get_wikipedia_summary(lesson_title)
    
    # Get external links
    external_links = get_open_education_links(topic_slug, lesson_title)
    
    # Generate AI explanation if API key available
    ai_explanation = ''
    ai_simple = ''
    if use_ai and getattr(settings, 'OPENAI_API_KEY', None):
        try:
            from apps.ai_assistant.ai_service import AIService
            ai_service = AIService()
            ai_explanation = ai_service.explain_concept(lesson_title, simple=False)
            ai_simple = ai_service.explain_concept(lesson_title, simple=True)
        except Exception as e:
            print(f"AI explanation error: {e}")
    
    # Save to cache
    explanation_data = {
        'wikipedia_summary': wiki.get('summary', ''),
        'ai_explanation': ai_explanation,
        'ai_simple_explanation': ai_simple,
        'related_concepts': [],
        'external_links': external_links,
    }
    
    LessonExplanation.objects.update_or_create(
        lesson_title=lesson_title,
        topic_slug=topic_slug,
        defaults=explanation_data
    )
    
    return explanation_data


def get_all_lesson_resources(lesson_title: str, topic_slug: str, level: str = 'beginner') -> dict:
    """
    Get all resources for a lesson:
    - YouTube videos (cached, filtered)
    - Wikipedia explanation
    - AI explanation
    - External education links
    """
    return {
        'videos': get_lesson_videos(lesson_title, topic_slug, level),
        'explanation': get_lesson_explanation(lesson_title, topic_slug),
        'external_links': get_open_education_links(topic_slug, lesson_title),
    }
