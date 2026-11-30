# Zira: Desktop Voice Assistant

A Python voice assistant for Windows that listens for spoken requests and answers aloud: time, date, Wikipedia, websites, music, screenshots, weather, WhatsApp messages, jokes and riddles.

[![docker](https://github.com/saranshnaik/sem3-oops-project/actions/workflows/docker.yml/badge.svg)](https://github.com/saranshnaik/sem3-oops-project/actions/workflows/docker.yml)
![Python](https://img.shields.io/badge/language-Python-3776AB)
![Docker](https://img.shields.io/badge/docker-tests%20only-2496ED)

## Demo

Screenshot: N/A (a voice assistant has no UI). Output of the headless tests, which drive the same command classes with a fake assistant:

```text
test_commands_are_logged ... ok
test_date_has_ordinal_suffix ... ok
test_exit_says_goodbye ... ok
test_introduction ... ok
test_joke_falls_back_when_offline ... ok
test_small_talk ... ok
test_time ... ok
test_unknown_request ... ok
test_whatsapp_number_validation ... ok
```

## Problem

Doing small desktop tasks by hand (checking the time, looking something up, sending a message) interrupts whatever you are doing. This project, built for the course CS201 (Object-Oriented Design and Programming), is a voice assistant that handles them by speech, and a showcase of object-oriented design: a Command pattern with one class per capability.

## Features

| Feature | What it does |
|---|---|
| Time, date | Speaks the current time and date |
| Wikipedia | Searches and reads a summary |
| Websites | Opens a site by name |
| Music | Plays a song from the local music folder (Windows) |
| Screenshot | Takes and saves a screenshot |
| Weather | Current weather for a city (OpenWeatherMap) |
| WhatsApp | Sends a message to a spoken number (PyWhatKit) |
| Jokes, riddles | Fetches a joke; asks a riddle and checks the answer |
| Logging | Writes each command to `logs.txt` |

## Architecture

```mermaid
flowchart LR
    M[Microphone] --> VA["VoiceAssistant.listen()<br/>Google speech recognition"]
    VA --> TM["TaskManager.feature(query)"]
    TM --> C{"Command"}
    C --> T[TimeCommand] & D[DateCommand] & W[WikipediaCommand] & O[OpenWebsiteCommand] & P[PlayMusicCommand] & S[ScreenshotCommand] & WE[WeatherCommand] & WA[WhatsAppCommand] & J[JokeCommand] & R[RiddleCommand]
    T & D & W & O & P & S & WE & WA & J & R --> SP["VoiceAssistant.speak()<br/>pyttsx3"]
    TM --> L["Logger → logs.txt"]
```

`Command` is an abstract base class with `execute()`. `TaskManager` reads the recognised text, picks a command class and runs it; every command talks back through the assistant.

## Tech stack

| Part | Choice |
|---|---|
| Language | Python 3 |
| Speech | `SpeechRecognition` (Google recognizer), `pyttsx3` |
| Services | Wikipedia, OpenWeatherMap, official-joke-api, riddles-api, WhatsApp Web via `pywhatkit` |
| Desktop control | `pyautogui`, `psutil`, `webbrowser` |
| Docker | `python:3.11-slim`, non-root user (uid 10001): **runs the unit tests only** |
| CI | GitHub Actions: build the test image and run the tests on push, pull request and monthly |

## Quickstart (Docker)

The assistant needs a microphone, speakers and a desktop, so it **cannot run in a container**. Docker here only validates the code: it installs the dependencies and runs the unit tests in `tests/`.

```bash
git clone https://github.com/saranshnaik/sem3-oops-project.git && cd sem3-oops-project
docker build -t voice-assistant-tests:local .
docker run --rm voice-assistant-tests:local
```

Same checks plus a non-root check:

```bash
sh scripts/smoke-test.sh
```

## Local development (without Docker)

Windows is recommended (`os.startfile()` and Windows music-folder paths are used); a working microphone and internet access are required.

```bash
pip install -r requirements.txt
python project.py
python -m unittest discover -s tests -v      # no microphone needed
```

## Project structure

```text
project.py            the assistant (Command classes, TaskManager, Logger, VoiceAssistant)
tests/                headless unit tests (fake assistant; only pyautogui and pywhatkit are mocked)
requirements.txt      pip dependencies
reference.py, test.py, test2.py   earlier drafts and experiments
*.mdj, *.mfj, *.jpg, *.png, *.svg, *.pdf   UML class/use-case diagrams, fragments and the final presentation (many are duplicates)
logs.txt, general_log.txt, PyWhatKit_DB.txt   logs created while developing
Dockerfile, scripts/smoke-test.sh, .github/workflows/docker.yml
```

## Results / metrics

N/A: no evaluation. The 9 unit tests pass in the container.

## Limitations & roadmap

- **A free OpenWeatherMap API key is hard-coded in `project.py` and `test.py`, and it is also in the Git history. Revoke it and load a new one from an environment variable.** (I did not change the code in this rework.)
- **`PyWhatKit_DB.txt` is committed and contains phone numbers and messages of people other than the author.** Consider removing it from the repository.
- Windows-oriented; voice input and output cannot be tested in Docker.
- Several features depend on third-party web services that can change or go away.
- Roadmap: read the weather key from the environment, a `.gitignore` for log files, tests for more commands (with mocked services), a cross-platform music player.

## References

- Course CS201, Object-Oriented Design and Programming (class diagrams, use cases and presentation are in this repository).
- Libraries: SpeechRecognition, pyttsx3, wikipedia, PyAutoGUI, PyWhatKit, requests, psutil.
- Author: Saransh.

## License

No license granted; all rights reserved.
