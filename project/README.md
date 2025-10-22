# PHONK BEAT EXPLORER

## Video Demo: <https://youtu.be/Dk77MOwnyDo>

## Project Content
### Root Directory
The root directory, named `project`, contains all the files related to this project.

### project.py
This is the main script where the core code of the project is implemented. Users will run this file to interact with the program.

### README.md
This file serves as a comprehensive guide for using the program. It includes instructions, troubleshooting tips, and answers to common questions.

### requirements.txt
This file lists all the additional libraries required to run the project. It ensures that users can easily set up the environment by installing the necessary dependencies.

### test_project.py
This file includes a set of tests designed to verify the functionality of the program's features. It helps ensure that the code operates as intended and catches any potential issues.

## Description

Welcome to my CS50 Python Final Project!

This project aims to share the **Phonk** genre music with as many people as possible, celebrating a vibrant symbol of the Brazilian culture🕺💃.
I invite you to discover and enjoy the beats and rhythms that define **Phonk**.

![Alt text](https://media.tenor.com/inlN3kf66DcAAAAM/lucas-paqueta-brazil.gif)

Here, I've curated a collection of **Phonk** sub-genres for you to experience what a good beat truly sounds like 😎. This program is designed for listeners unfamiliar with the genre, offering a pre-selected list of playlists to ensure a rich and smooth listening experience. After choosing a sub-genre based on the playlist, you can select from 20 tracks, each highlighted by title, views, and likes. Feel free to use your own criteria for choosing songs, and don't hesitate to explore and experiment as much as you like.

## Installation

### API
This project utilizes the ***YouTube Data API V3*** to fetch data directly from YouTube, providing you with only the necessary features. However, to fully enjoy this application and use it regularly, you'll likely need to create your own YouTube API Key.

But don't worry, I've got you🖖🏼. Let me guide you through the process of creating your own API Key without any stress. Just hold my hand 🖐🏼, and let's dive into it together. Who knows?🤷🏻‍♂️ Maybe this experience will spark an interest in coding and its applications for you!

#### 1 - Google Account
>If you already have an Google account you can jump this step and go straigth to the next one.

There may be some of you who don't have a Google account yet. Unfortunately, since this project uses a YouTube API Key, you won't be able to start the code without creating one.

I'm really sorry😭. I can't guide you through the account creation process directly—I know I promised, but I'd spend half of my life-span if I do💀. For this situation, I separated a google official link to help you, there it is: [How to create you account](https://support.google.com/accounts/answer/27441?hl=en).

Please don't forget to come back! My hand is waiting to guide you through the rest of the setup🖐🏻.

#### 2 - Google Cloud Platform Console
- Got to Google Cloud Platform Console. There is the link: [Google Cloud Platform Console](https://console.cloud.google.com/).

#### 3 - Create a new project
- Click on the project dropdown at the top.
- Choose "New Project" and provide a name (e.g., "youtube-api-project").

#### 4 - Enable the YouTube Data API
- In your new project, go to the API Library (search "API Library" in the top search bar).
- Search for "YouTube Data API v3" and click on it.
- Click the "Enable" button.

#### 5 - Navigate to Credentials
- In your Google Cloud project, go to "APIs & Services" -> "Credentials".

#### 6 - Create Credentials
- Click "Create Credentials" and select "API key".

#### 7 - Copy Your Keys
- A popup will display your newly generated API key. Make sure to copy it down securely—you won't be able to view the full key again.

>**🔊DISCLAIMER: THIS PROJECT IS INTENDED FOR RECREATIONAL PURPOSES ONLY. IF YOU DECIDE TO SHARE IT, PLEASE ENSURE YOU DO SO WITHOUT INCLUDING YOUR API KEY. THE API KEY IS A CRITICAL SECURITY FEATURE AND IS LINKED TO YOUR ACCOUNT.**

### Additional Libraries
Unfortunately, Python alone doesn't cover all the necessary features to pull off a project like this. But don't worry! I've listed all the additional libraries needed in the `requirements.txt` file, which you can find in the root directory named `project`.

If you'd rather see the libraries and install them manually, here they are:

    pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
    pip install browserdriver
    pip install tqdm
    pip install colorama
    pip install rich

You can copy and paste each command into your terminal👨🏻‍💻.

>**Look at you going🥰. Now you're all set to enjoy some bangers😝.**
>**Didn't I say I'd help you out? Now let go of my hand—it's getting a bit sweaty, to be honest👋🏻. JK🤣.**

## Usage
After setting up the project, here's how to start the program and enjoy some Phonk music:

### 1 - Run the program
- Open your terminal and navigate to the project directory. Run the following command:
```
    python project.py
```
### 2 - Welcome screen
- You'll see a welcome message:
```
    Welcome to my project!
    Phonk is now a well-known music genre, and in this program you'll have the opportunity to listen to one of those hits.
    Please, choose one of the Phonk sub-genres below!
```
### 3 - Choose a Phonk playlist
- A list of available Phonk playlists will be displayed:
```
        Available Phonk Playlists
        ┏━━━━━┳━━━━━━━━━━━━━━━━━┓
        ┃ #   ┃ Playlist Name   ┃
        ┡━━━━━╇━━━━━━━━━━━━━━━━━┩
        │ 1   │ House Phonk     │
        │ 2   │ Gym Rat Phonk   │
        │ 3   │ Brazilian Phonk │
        │ 4   │ Wave Phonk      │
        └─────┴─────────────────┘
```
- You'll be prompted with a question: `Enter the number of your choice: `. This is where you'll be choosing the playlist by typing its index in the first column.

### 4 - Select a music track
- After selecting the playlist, you'll see a list of available videos:
```
                        Available Videos
        ┏━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━┓
        ┃ #   ┃ Video Title         ┃ Views    ┃ Likes  ┃
        ┡━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━┩
        │ 1   │ ODIUM               │ 20682605 │ 239972 │
        │ 2   │ BLOODY TEAR         │ 906733   │ 6847   │
        │ 3   │ INFINITY VOLUME TWO │ 683123   │ 6314   │
        │ 4   │ TOKYO               │ 577972   │ 4818   │
        │ 5   │ DISTORTION          │ 2661271  │ 24309  │
        │ 6   │ SPACE ATTACK        │ 829815   │ 6709   │
        │ 7   │ STAR WAY            │ 353099   │ 2873   │
        │ 8   │ LAST DAWN           │ 316754   │ 3044   │
        │ 9   │ CYBERSITY           │ 670843   │ 6283   │
        │ 10  │ EVOLUTION           │ 607960   │ 6184   │
        │ 11  │ NORTHERN DISTRICT   │ 51822    │ 1008   │
        │ 12  │ UNDERGROUND         │ 56815    │ 489    │
        │ 13  │ Alpha               │ 625333   │ 5602   │
        │ 14  │ DEMICE              │ 58788    │ 680    │
        │ 15  │ KISMET              │ 99804    │ 905    │
        │ 16  │ MISERY              │ 52605    │ 436    │
        │ 17  │ OSAKA               │ 440348   │ 4842   │
        │ 18  │ NEVER EXISTED       │ 776211   │ 10936  │
        │ 19  │ BLUR                │ 1124080  │ 12989  │
        │ 20  │ SATURN              │ 96962    │ 1165   │
        └─────┴─────────────────────┴──────────┴────────┘
```
- You'll be prompted with another question, but regarding to your music choice: `Which music would you like to listen to? `. Type the number corresponding to your track choice.

### 5 - Processing and playback
- The program will display a processing bar as it prepares to play your selected video:
```
    Processing music...: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 100/100 [00:03<00:00, 33.17it/s]
```
- This progress bar is mainly for visual effect. Once it reaches 100%, the video will automatically play.

>NOTE: Depending on your system settings, you may be prompted to allow automatic redirection to the video. A popup will appear asking for your permission—simply agree to proceed.

## Thanks!
This is my very first project beyond the Psets from CS50, and it's been quite a journey! I've certainly lost some good nights of sleep and had my fair share of headaches from coding and brainstorming ideas. It was tiring, but also incredibly rewarding. I'm still a newbie in the world of programming, but I've learned so much and gained valuable skills and experiences along the way.

I want to thank everyone for trying out my first project. I hope you enjoy using it as much as I enjoyed creating it. Here's to many more projects in the future!😆❤
