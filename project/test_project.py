import pytest
from project import (
    youtube_service,
    playlist_data,
    videos_data,
    show_videos
)
from rich.console import Console

#Creating a YouTube service
@pytest.fixture(scope="module")
def youtube():
    return youtube_service()

def test_youtube_service():
    assert youtube is not None

def test_playlist_data():
    playlist_id = "PLS4jAfE9d3aL94AA25XAeD-X7N7cRJBaM"
    playlist_items = playlist_data(playlist_id)
    assert isinstance(playlist_items, list)
    assert len(playlist_items) > 0

def test_videos_data():
    playlist_items = [
         {"snippet":{"resourceId":{"videoId": "OgmMJGEhwxw"}}},
         {"snippet":{"resourceId":{"videoId": "AqnDPbxXfqk"}}},
    ]
    video_data = videos_data(playlist_items)
    assert isinstance(video_data, list)
    assert len(video_data) > 0

def test_show_videos(capsys):
    console = Console()
    video_data = [
        {
            "snippet": {"title": "Sahara"},
            "statistics": {"viewCount": "87328936", "likeCount": "1272856"},
        },
        {
            "snippet": {"title": "HORIZON"},
            "statistics": {"viewCount": "31648920", "likeCount": "357624"},
        },
    ]
    show_videos(video_data)
    captured = capsys.readouterr()
    assert "Sahara" in captured.out
    assert "HORIZON" in captured.out

