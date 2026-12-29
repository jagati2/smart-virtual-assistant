# Smart virtual assistant

Steve is a voice assistant for Windows, written in Python. It listens through your microphone, works out what you asked for and answers out loud.

## What you can say

| Say | What Steve does |
| --- | --- |
| "Alan Turing Wikipedia" | Reads a short Wikipedia summary |
| "Open YouTube", "Open Google", "Open Stack Overflow" | Opens the website |
| "Play music" | Plays the first MP3 in your music folder |
| "What is the time" | Tells you the time |
| "Send email" | Takes a message, reads it back, and sends it if you say yes |
| "Stop" | Closes the assistant |

## Run it

You need Windows, Python and a microphone.

1. Install the packages:

   ```
   pip install -r requirements.txt
   ```

2. To use email or music, copy `Steve/.env.example` to `Steve/.env` and fill it in. For Gmail, use an app password, not your normal one. Git ignores `.env`, so your details stay on your machine.

3. Start Steve:

   ```
   python Steve/Steve.py
   ```

Speech is turned into text by Google's speech service, so you need an internet connection.
