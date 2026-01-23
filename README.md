# JARVIS – Python Command-Line Assistant

**JARVIS** is a Python-based **command-line automation assistant** designed to perform everyday system and web-based tasks through a clean, interactive CLI interface.
  
It is designed to be operated entirely from the terminal, prioritizing fast, simple and direct control.

---

## Features

- **Voice based** response  
- **Website launching** and **YouTube Search**  
- **System applications** launcher  
- **Capture screenshots** with timestamps
- **Current time** display  
- **Send WhatsApp messages** using WhatsApp Web  
- **Lock system**  
- **Working setup** launch
- **Run a safe automation demo mode**  

---

## Tools and Libraries

- Python 3  
- `pyttsx3` – text-to-speech  
- `pyautogui` – system automation  
- `pywhatkit` – WhatsApp automation  
- `colorama` – CLI formatting and coloured terminal   
- Standard libraries: `os`, `sys`, `time`, `datetime`, `webbrowser`

---

## Project Structure

```
jarvis-cli/
├── jarvis.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### 1: Clone the Repository
```bash
git clone https://github.com/PuneetJha20/jarvis-cli.git
cd jarvis-cli
  
pip install -r requirements.txt 
```

### Option 2: Download ZIP

1. Open the repository on GitHub  
2. Click `Code` `Download ZIP`  
3. Extract the files  
4. Open a terminal in the project folder  
5. Install dependencies: ` pip install -r requirements.txt `  

---

## Requirements

- Python 3.8 or higher  
- Windows (automation features are Windows-focused)  
- Internet connection for web features  
- WhatsApp Web logged in for messaging

---

## Running Jarvis

``` python jarvis.py ```

Once started, JARVIS waits for user commands in the terminal.

---

## Available Commands

Users can interact using command names or menu options.

**Main commands include:**

- Search on youtube
- Open system app
- Take screenshot
- Current time
- Text at whatsapp
- Lock device
- Open working setup
- Jarvis Automation Demo
- About developer
- Exit Jarvis 

Type `help` inside the program to see the full list.

---

## Notes

- A stable internet connection is required for WhatsApp Web features 
- Avoid using keyboard or mouse while automation tasks are running 
- `pyautogui` safety **Failsafe** is enabled  
- Screenshots are saved locally  
- Designed primarily for Windows systems

--- 

## Possible Additions

- Voice control over jarvis
- Graphical User Interface
- Additional automation command
- General Bug Fixes
