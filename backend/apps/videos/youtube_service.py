"""YouTube video service - Uses YouTube API for unique videos per topic"""
import requests
import json
import hashlib
import re
from urllib.parse import quote_plus
from django.conf import settings


# In-memory cache
_video_cache = {}


def search_videos(query: str, max_results: int = 3, language: str = 'en') -> list:
    """Search for videos - YouTube API first for unique results"""
    query_clean = query.lower().strip()
    
    # Cache key
    cache_key = hashlib.md5(query_clean.encode()).hexdigest()
    if cache_key in _video_cache:
        return _video_cache[cache_key]
    
    # Try YouTube API FIRST for unique videos
    api_key = getattr(settings, 'YOUTUBE_API_KEY', '')
    if api_key and api_key not in ('', 'your-youtube-api-key-here'):
        results = _search_with_youtube_api(query, api_key, max_results, language)
        if results:
            _video_cache[cache_key] = results
            return results
    
    # Fallback to verified database if API fails
    video = _find_verified_video(query_clean)
    if video:
        _video_cache[cache_key] = [video]
        return [video]
    
    # Final fallback to search link
    fallback = _create_search_fallback(query)
    _video_cache[cache_key] = fallback
    return fallback


def _search_with_youtube_api(query: str, api_key: str, max_results: int, language: str) -> list:
    """Search using YouTube Data API v3"""
    params = {
        'part': 'snippet',
        'q': f"{query} tutorial",
        'type': 'video',
        'videoCategoryId': '27',  # Education
        'maxResults': max_results,
        'key': api_key,
        'videoEmbeddable': 'true',
        'relevanceLanguage': language,
        'safeSearch': 'strict',
        'order': 'relevance',
    }

    try:
        resp = requests.get('https://www.googleapis.com/youtube/v3/search', params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        items = data.get('items', [])
        
        if not items:
            return []
        
        # Get video IDs for duration lookup
        video_ids = [item['id']['videoId'] for item in items]
        durations = _get_video_durations(video_ids, api_key)
        
        results = []
        for item in items[:max_results]:
            vid_id = item['id']['videoId']
            snippet = item['snippet']
            
            results.append({
                'youtube_id': vid_id,
                'youtube_url': f"https://www.youtube.com/watch?v={vid_id}",
                'embed_url': f"https://www.youtube.com/embed/{vid_id}?rel=0&modestbranding=1",
                'title': snippet.get('title', ''),
                'channel_name': snippet.get('channelTitle', ''),
                'thumbnail_url': snippet.get('thumbnails', {}).get('high', {}).get('url', ''),
                'duration_seconds': durations.get(vid_id, 0),
                'view_count': 0,
                'quality_score': 9.0,
            })
        
        return results
    except Exception as e:
        print(f"YouTube API error: {e}")
        return []


def _get_video_durations(video_ids: list, api_key: str) -> dict:
    """Get video durations using YouTube API"""
    if not video_ids:
        return {}
    
    try:
        params = {
            'part': 'contentDetails',
            'id': ','.join(video_ids),
            'key': api_key,
        }
        resp = requests.get('https://www.googleapis.com/youtube/v3/videos', params=params, timeout=10)
        resp.raise_for_status()
        
        durations = {}
        for item in resp.json().get('items', []):
            vid_id = item['id']
            duration_str = item.get('contentDetails', {}).get('duration', 'PT0S')
            durations[vid_id] = _parse_duration(duration_str)
        
        return durations
    except Exception as e:
        print(f"Duration fetch error: {e}")
        return {}


def _parse_duration(duration_str: str) -> int:
    """Parse ISO 8601 duration to seconds (e.g., PT1H30M15S)"""
    import re
    hours = minutes = seconds = 0
    
    h_match = re.search(r'(\d+)H', duration_str)
    m_match = re.search(r'(\d+)M', duration_str)
    s_match = re.search(r'(\d+)S', duration_str)
    
    if h_match:
        hours = int(h_match.group(1))
    if m_match:
        minutes = int(m_match.group(1))
    if s_match:
        seconds = int(s_match.group(1))
    
    return hours * 3600 + minutes * 60 + seconds


# Verified fallback videos (only used if YouTube API fails)
VERIFIED_VIDEOS = {
    "physics": {"id": "ZM8ECpBuQYE", "title": "Introduction to Physics", "channel": "CrashCourse", "duration": 660},
    "motion": {"id": "OoO5d5P0Jn4", "title": "Motion in a Straight Line", "channel": "CrashCourse", "duration": 600},
    "newton": {"id": "kKKM8Y-u7ds", "title": "Newton's Laws of Motion", "channel": "CrashCourse", "duration": 660},
    "energy": {"id": "w4QFJb9a8vo", "title": "Work, Energy, and Power", "channel": "CrashCourse", "duration": 600},
    "gravity": {"id": "7gf6YpdvtE0", "title": "Gravity", "channel": "CrashCourse", "duration": 660},
    "waves": {"id": "TfYCnOvNnFU", "title": "Waves", "channel": "CrashCourse", "duration": 600},
    "electricity": {"id": "x1-SibwIPM4", "title": "Electricity", "channel": "CrashCourse", "duration": 600},
    "magnetism": {"id": "s94suB5uLWw", "title": "Magnetism", "channel": "CrashCourse", "duration": 660},
    "momentum": {"id": "XFhntPxow0U", "title": "Momentum", "channel": "Khan Academy", "duration": 540},
    "vector": {"id": "fNk_zzaMoSs", "title": "Vectors", "channel": "3Blue1Brown", "duration": 1080},
    "calculus": {"id": "WUvTyaaNkzM", "title": "Calculus", "channel": "3Blue1Brown", "duration": 1200},
    "algebra": {"id": "NybHckSEQBI", "title": "Algebra", "channel": "The Organic Chemistry Tutor", "duration": 2700},
    "python": {"id": "rfscVS0vtbw", "title": "Python Full Course", "channel": "freeCodeCamp.org", "duration": 14400},
    "javascript": {"id": "PkZNo7MFNFg", "title": "JavaScript Full Course", "channel": "freeCodeCamp.org", "duration": 12600},
    "sql": {"id": "HXV3zeQKqGY", "title": "SQL Full Course", "channel": "freeCodeCamp.org", "duration": 14400},
    "react": {"id": "bMknfKXIFA8", "title": "React Full Course", "channel": "freeCodeCamp.org", "duration": 21600},
    "django": {"id": "F5mRW0jo-U4", "title": "Django Tutorial", "channel": "Programming with Mosh", "duration": 3600},
    "git": {"id": "RGOj5yH7evk", "title": "Git and GitHub", "channel": "freeCodeCamp.org", "duration": 3600},
}


def _find_verified_video(query: str) -> dict:
    """Find from verified fallback videos"""
    query = re.sub(r"[^a-z0-9\s]", " ", query.lower())
    query_words = set(query.split())
    
    for key, video in VERIFIED_VIDEOS.items():
        if key in query_words:
            return _format_video(video)
    
    # Default to physics intro
    return _format_video(VERIFIED_VIDEOS.get('physics'))


def _format_video(video: dict) -> dict:
    """Format video response"""
    if not video:
        return None
    vid_id = video['id']
    return {
        'youtube_id': vid_id,
        'youtube_url': f"https://www.youtube.com/watch?v={vid_id}",
        'embed_url': f"https://www.youtube.com/embed/{vid_id}?rel=0&modestbranding=1",
        'title': video['title'],
        'channel_name': video['channel'],
        'thumbnail_url': f"https://img.youtube.com/vi/{vid_id}/hqdefault.jpg",
        'duration_seconds': video.get('duration', 0),
        'view_count': 0,
        'quality_score': 9.0,
    }


def _create_search_fallback(query: str) -> list:
    """Create YouTube search link as fallback"""
    encoded = quote_plus(query + " tutorial")
    return [{
        'youtube_id': 'search',
        'youtube_url': f'https://www.youtube.com/results?search_query={encoded}',
        'embed_url': '',
        'title': f'Find videos: {query}',
        'channel_name': 'YouTube Search',
        'thumbnail_url': '',
        'duration_seconds': 0,
        'view_count': 0,
        'quality_score': 5.0,
        'is_search': True,
        'search_url': f'https://www.youtube.com/results?search_query={encoded}',
    }]


def get_video_embed_for_topic(topic: str, step_title: str = '') -> dict:
    """Get video for a topic"""
    query = step_title if step_title else topic
    videos = search_videos(query, max_results=1)
    return videos[0] if videos else _create_search_fallback(query)[0]
