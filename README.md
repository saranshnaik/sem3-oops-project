# Voice Assistant

A basic **desktop voice assistant** developed in Python. The assistant uses speech recognition and text-to-speech to interact with the user and perform various desktop and web-based tasks.

## Features

- Voice-based interaction
- Text-to-speech responses
- Speech recognition using Google Speech Recognition
- Tell the current time and date
- Search Wikipedia
- Open websites
- Play music from the local music folder
- Take screenshots
- Get weather information
- Send WhatsApp messages
- Tell jokes
- Ask riddles
- Log executed commands
- Basic conversational responses

## Commands / Capabilities

The assistant can handle requests such as:

| Feature | Description |
|---|---|
| Time | Tells the current time |
| Date | Tells the current date |
| Wikipedia | Searches Wikipedia and provides a summary |
| Websites | Opens supported websites or attempts to construct a URL |
| Music | Searches and plays songs from the local music folder |
| Screenshot | Takes and saves a screenshot |
| Weather | Fetches current weather information for a city |
| WhatsApp | Sends a WhatsApp message |
| Jokes | Fetches a random joke |
| Riddles | Fetches or generates a riddle and checks the answer |

These capabilities are implemented as separate command classes managed by the `TaskManager` class.

## Technologies Used

- **Python**
- **SpeechRecognition**
- **pyttsx3**
- **Wikipedia API**
- **OpenWeatherMap API**
- **PyAutoGUI**
- **PyWhatKit**
- **Requests**
- **psutil**
- **Webbrowser**

## Design

The project uses a basic **Command Pattern** architecture. A base `Command` class is extended by individual command classes such as:

- `TimeCommand`
- `DateCommand`
- `WikipediaCommand`
- `WhatsAppCommand`
- `WeatherCommand`
- `ScreenshotCommand`
- `PlayMusicCommand`
- `JokeCommand`
- `RiddleCommand`

The `TaskManager` interprets the user's query and selects the appropriate command.

## How to Run

Install the required Python packages:

```bash
pip install pyttsx3 SpeechRecognition wikipedia pyautogui pywhatkit requests psutil
```

Run the main program:

```bash
python project.py
```

A working microphone is required for voice input.

## Project Structure

The repository contains the main Python implementation along with UML diagrams, use-case diagrams, documentation, logs, and test files.

```text
project/
├── project.py
├── reference.py
├── test.py
├── test2.py
├── logs.txt
├── general_log.txt
├── Class diagram / Use-case files
└── supporting documentation
```

## Notes

Some files in the repository are **intermediate, duplicate, or documentation-related files** created during development, including multiple versions of class diagrams, use-case diagrams, images, logs, and presentation files.

**For running or understanding the actual project, these unnecessary/duplicate files can be ignored.** The primary implementation is contained in `project.py`.

## Requirements

- Python 3.x
- Working microphone
- Internet connection for features such as Wikipedia, weather, riddles, and speech recognition
- Windows is recommended because the project uses Windows-specific functionality such as `os.startfile()` and Windows music-directory paths.

## Author

Saransh

## Purpose

This project was developed as an assignment submission to demonstrate **Python, object-oriented programming, speech recognition, APIs, the Command Design Pattern, file handling, and desktop automation** for the course CS201 (Object-Oriented Design and Programming) through a practical voice assistant.
