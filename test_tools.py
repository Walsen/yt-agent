"""
Test YouTube tools independently
"""
import os
from dotenv import load_dotenv
from youtube_tools import search_youtube_videos, get_video_details, search_channel_videos

load_dotenv()


def test_search():
    """Test video search"""
    print("Testing video search...")
    result = search_youtube_videos(
        query="python programming tutorial",
        max_results=5,
        order="relevance"
    )
    
    if result['success']:
        print(f"Found {result['total_results']} videos:")
        for video in result['videos']:
            print(f"  - {video['title']} by {video['channel']}")
            print(f"    URL: {video['url']}")
    else:
        print(f"Error: {result['error']}")
    print()


def test_video_details():
    """Test getting video details"""
    print("Testing video details...")
    # Using a well-known video ID
    result = get_video_details("dQw4w9WgXcQ")
    
    if result['success']:
        video = result['video']
        print(f"Title: {video['title']}")
        print(f"Channel: {video['channel']}")
        print(f"Views: {video['view_count']:,}")
        print(f"Likes: {video['like_count']:,}")
        print(f"URL: {video['url']}")
    else:
        print(f"Error: {result['error']}")
    print()


def test_channel_search():
    """Test channel video search"""
    print("Testing channel search...")
    result = search_channel_videos(
        channel_name="Fireship",
        max_results=5,
        order="date"
    )
    
    if result['success']:
        print(f"Found {result['total_results']} videos from {result['channel']}:")
        for video in result['videos']:
            print(f"  - {video['title']}")
            print(f"    URL: {video['url']}")
    else:
        print(f"Error: {result['error']}")
    print()


if __name__ == '__main__':
    if not os.getenv('YOUTUBE_API_KEY'):
        print("Error: YOUTUBE_API_KEY not set")
        exit(1)
    
    test_search()
    test_video_details()
    test_channel_search()
