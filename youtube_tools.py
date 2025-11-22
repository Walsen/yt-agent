"""
YouTube search tools for Strands Agent
"""
import os
from typing import Optional
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from strands import tool


def get_youtube_client():
    """Initialize YouTube API client"""
    api_key = os.getenv('YOUTUBE_API_KEY')
    if not api_key:
        raise ValueError("YOUTUBE_API_KEY environment variable not set")
    return build('youtube', 'v3', developerKey=api_key)


@tool
def search_youtube_videos(
    query: str,
    max_results: int = 10,
    order: str = 'relevance',
    published_after: Optional[str] = None
) -> dict:
    """
    Search YouTube videos by query.
    
    Args:
        query: Search query string (e.g., "machine learning tutorial")
        max_results: Maximum number of results to return (1-50, default 10)
        order: Sort order - one of: relevance, date, rating, viewCount, title
        published_after: Filter videos published after this date (ISO 8601 format, e.g., '2024-01-01T00:00:00Z')
    
    Returns:
        Dictionary with search results including video titles, descriptions, channels, and metadata
    """
    try:
        youtube = get_youtube_client()
        
        search_params = {
            'q': query,
            'part': 'snippet',
            'type': 'video',
            'maxResults': min(max_results, 50),
            'order': order
        }
        
        if published_after:
            search_params['publishedAfter'] = published_after
        
        response = youtube.search().list(**search_params).execute()
        
        videos = []
        for item in response.get('items', []):
            videos.append({
                'video_id': item['id']['videoId'],
                'title': item['snippet']['title'],
                'description': item['snippet']['description'][:200] + '...' if len(item['snippet']['description']) > 200 else item['snippet']['description'],
                'channel': item['snippet']['channelTitle'],
                'published_at': item['snippet']['publishedAt'],
                'url': f"https://www.youtube.com/watch?v={item['id']['videoId']}"
            })
        
        return {
            'success': True,
            'query': query,
            'total_results': len(videos),
            'videos': videos
        }
    
    except HttpError as e:
        return {
            'success': False,
            'error': f"YouTube API error: {str(e)}"
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Error: {str(e)}"
        }


@tool
def get_video_details(video_id: str) -> dict:
    """
    Get detailed information about a specific YouTube video.
    
    Args:
        video_id: YouTube video ID (e.g., 'dQw4w9WgXcQ')
    
    Returns:
        Dictionary with detailed video information including statistics, duration, tags, etc.
    """
    try:
        youtube = get_youtube_client()
        
        response = youtube.videos().list(
            part='snippet,statistics,contentDetails',
            id=video_id
        ).execute()
        
        if not response.get('items'):
            return {
                'success': False,
                'error': 'Video not found'
            }
        
        video = response['items'][0]
        
        return {
            'success': True,
            'video': {
                'video_id': video_id,
                'title': video['snippet']['title'],
                'description': video['snippet']['description'],
                'channel': video['snippet']['channelTitle'],
                'published_at': video['snippet']['publishedAt'],
                'duration': video['contentDetails']['duration'],
                'view_count': int(video['statistics'].get('viewCount', 0)),
                'like_count': int(video['statistics'].get('likeCount', 0)),
                'comment_count': int(video['statistics'].get('commentCount', 0)),
                'tags': video['snippet'].get('tags', []),
                'url': f"https://www.youtube.com/watch?v={video_id}"
            }
        }
    
    except HttpError as e:
        return {
            'success': False,
            'error': f"YouTube API error: {str(e)}"
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Error: {str(e)}"
        }


@tool
def search_channel_videos(
    channel_name: str,
    max_results: int = 10,
    order: str = 'date'
) -> dict:
    """
    Search for videos from a specific YouTube channel.
    
    Args:
        channel_name: Name of the YouTube channel
        max_results: Maximum number of results to return (1-50, default 10)
        order: Sort order - one of: relevance, date, rating, viewCount, title
    
    Returns:
        Dictionary with videos from the specified channel
    """
    try:
        youtube = get_youtube_client()
        
        # First, search for the channel
        channel_response = youtube.search().list(
            q=channel_name,
            part='snippet',
            type='channel',
            maxResults=1
        ).execute()
        
        if not channel_response.get('items'):
            return {
                'success': False,
                'error': f"Channel '{channel_name}' not found"
            }
        
        channel_id = channel_response['items'][0]['id']['channelId']
        
        # Now search for videos from this channel
        videos_response = youtube.search().list(
            channelId=channel_id,
            part='snippet',
            type='video',
            maxResults=min(max_results, 50),
            order=order
        ).execute()
        
        videos = []
        for item in videos_response.get('items', []):
            videos.append({
                'video_id': item['id']['videoId'],
                'title': item['snippet']['title'],
                'description': item['snippet']['description'][:200] + '...' if len(item['snippet']['description']) > 200 else item['snippet']['description'],
                'published_at': item['snippet']['publishedAt'],
                'url': f"https://www.youtube.com/watch?v={item['id']['videoId']}"
            })
        
        return {
            'success': True,
            'channel': channel_name,
            'channel_id': channel_id,
            'total_results': len(videos),
            'videos': videos
        }
    
    except HttpError as e:
        return {
            'success': False,
            'error': f"YouTube API error: {str(e)}"
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Error: {str(e)}"
        }
