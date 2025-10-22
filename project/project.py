from googleapiclient.discovery import build
import webbrowser
from tqdm import tqdm
import time
from colorama import Fore, Style, init
from rich.console import Console
from rich.table import Table
import os
from dotenv import load_dotenv

init()
console = Console()
load_dotenv()

# YouTube API Key
api_key = os.getenv("KEY_API")

# Possible playlist choices
playlists = {
    "House Phonk": "PLS4jAfE9d3aL94AA25XAeD-X7N7cRJBaM",
    "Gym Rat Phonk": "PL3SoH6sImC4reSFT3r25nJGkfnSO4m2_V",
    "Brazilian Phonk": "PLzhDvXTMYpOHKVfCkRgb-8iFihh1QuAgA",
    "Wave Phonk": "PLN3mk_U59jLp9BOnPyogDMe6Hw9Ge0ZM7",
}

def main():
    # Greeting to the user
    print()
    print(Fore.YELLOW + "Welcome to my project!" + Style.RESET_ALL)
    print(
        Fore.GREEN
        + "Phonk is now a well-known music genre, and in this program you'll have the opportunity to listen to one of those hits."
        + Style.RESET_ALL
    )
    print(
        Fore.YELLOW
        + "Please, choose one of the Phonk sub-genres below!"
        + Style.RESET_ALL
    )
    print()

    # Printing table with possible playlist choices
    table = Table(title="Available Phonk Playlists")
    table.add_column("#", style="dim", width=3)
    table.add_column("Playlist Name")
    for index, playlist_name in enumerate(playlists):
        table.add_row(str(index + 1), playlist_name)
    console.print(table)
    print()

    # User's choice input
    choice = int(input(f"Enter the number of your choice: ")) - 1
    print()
    if choice >= 0 and choice < len(playlists):
        playlist_choice = list(playlists.keys())[choice]
        playlist_id = playlists[playlist_choice]

    # Receiving the input back after extracting the desired data
    playlist_items = playlist_data(playlist_id)

    video_data = videos_data(playlist_items)

    # Print videos in the playlist by groups of 10
    show_videos(video_data)

    # Input to choose a determinate video
    chosen_video = int(input("Which music would you like to listen to? ")) - 1

    # Checking on the playlist if the video in question is available, separating it and redirecting
    if chosen_video >= 0 and chosen_video < len(video_data):
        selected_video = video_data[chosen_video]
        video_id = selected_video["id"]
        load_video(video_id)


def youtube_service():
    # Building the YouTube connection
    return build("youtube", "v3", developerKey=api_key)


def playlist_data(playlist_id):

    # Building the YouTube connection
    youtube = youtube_service()

    # Acessing playlist data and transforming into an usage variable
    request = youtube.playlistItems().list(
        part="snippet", playlistId=playlist_id, maxResults=20
    )
    response = request.execute()

    return response.get("items", [])


def videos_data(playlist_items):

    # Building the YouTube connection
    youtube = youtube_service()

    # extracting videos IDs from playlist
    videos_ids = [item["snippet"]["resourceId"]["videoId"] for item in playlist_items]

    # Acessing videos data and transforming into an usage variable
    request = youtube.videos().list(part="snippet, statistics", id=",".join(videos_ids))
    response = request.execute()

    return response.get("items", [])


def show_videos(video_data):

    # Printing table with possible playlist choices
    table = Table(title="Available Videos")
    table.add_column("#", style="dim", width=3)
    table.add_column("Video Title")
    table.add_column("Views")
    table.add_column("Likes")

    # Enumerating the videos in playlist, organizing by its titles and finally giving back a proper format to print
    for index, videos in enumerate(video_data):
        title = videos["snippet"]["title"]
        views = videos["statistics"].get("viewCount", "N/A")
        likes = videos["statistics"].get("likeCount", "N/A")
        table.add_row(str(index + 1), title, views, likes)

    console.print(table)
    print()


def load_video(video):
    # Graphic Detail
    print()
    for i in tqdm(range(100), desc="Processing music..."):
        time.sleep(0.03)
    # Opening the selected video on browser
    url = f"https://www.youtube.com//watch?v={video}"
    webbrowser.open_new_tab(url)


if __name__ == "__main__":
    main()
