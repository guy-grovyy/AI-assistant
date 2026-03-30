# Personal Voice Assistant (Python)

## Overview

This project is a personal voice assistant built using Python. It can perform tasks such as web automation, system control, fetching news and weather, and interacting through voice commands.

I originally developed this as my diploma major project at a time when I had limited resources but a strong motivation to build something practical. The goal was simple: automate my laptop using voice and understand how such systems actually work.

---

## Features

### Voice Interaction

* Speech recognition for voice input
* Text-to-speech for responses

### Web Automation

* Open Google and perform searches
* Open YouTube and play videos

### System Control

* Open and close applications (Notepad, Command Prompt, Chrome)
* Keyboard automation (tab switching, typing, scrolling)

### Utilities

* Voice-based calculator
* Current time
* Screenshot capture

### Information Services

* Latest news headlines
* Weather updates

### Additional

* Random jokes
* Interesting facts

---

## Technologies Used

* Python
* pyttsx3
* SpeechRecognition
* PyAudio
* pywhatkit
* pyautogui
* requests

---

## Project Structure

```
AI-assistant/
│── assistant.py
│── weather.py
│── news.py
│── requirements.txt
│── README.md
```

---

## Installation and Setup

1. Clone the repository

```
git clone https://github.com/your-username/AI-assistant.git
cd AI-assistant
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the assistant

```
python assistant.py
```

---

## Important Notes

* Replace the API keys in `weather.py` and `news.py` with your own keys
* Ensure microphone access is enabled
* Designed and tested on Windows

---

## Future Improvements

* Integration with AI-based responses
* Dynamic command learning
* Graphical user interface
* Improved modular design

---

## Motivation

This project reflects my early stage of learning, where I focused on building something functional rather than perfect. It represents experimentation, persistence, and the process of understanding how systems behave in real scenarios.

---

## Author

Ayush Grover

---

## Acknowledgement

If you find this project useful or interesting, consider exploring it further or building on top of it.