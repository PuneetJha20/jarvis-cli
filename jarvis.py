import os
import pyttsx3
import pyautogui
import webbrowser
import time
import datetime
import pywhatkit
import sys
from colorama import init, Fore, Style

os.system("cls")

pyautogui.FAILSAFE = True

# init(autoreset = True)
init()

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 130)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def type(text, delay = 0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    # print()

def reset():
    print(Style.RESET_ALL)


print(Fore.BLUE + "-" * 120)
print(Fore.CYAN + "=" * 56 +  " JARVIS " + "=" * 56 )
print(Fore.BLUE + "-" * 120 + "\n")
reset()

print(Fore.BLUE + Style.BRIGHT + "JARVIS")
speak("status online")
print(Fore.RED + "Status: ", end = "")
type(Fore.GREEN + Style.BRIGHT + "Online")
reset()

speak("command line interface mode activated")
print(Fore.RED + Style.BRIGHT + "Mode: ", end = "")
type(Fore.MAGENTA + Style.BRIGHT + "Command Interface")
reset()

print(Fore.RED + Style.BRIGHT + "\n" + "-" * 25 + " PRESS HELP FOR COMMAND INFO " + "-" * 25)
reset()

speak("Welcome to jarvis. How may i assist u today")
type(Fore.BLACK + Style.BRIGHT + "\nWelcome to jarvis. How may i assist u today\n")
reset()

def open_website():
    speak("Which website would u like to open sir")
    webpage = input("Which website u would like to open: ")
    speak(f"Opening {webpage}")
    type(f"Opening {webpage}...")
    webbrowser.open(f"https://www.{webpage}.com")
    print(" ")

def search_on_youtube():
    speak("What should i search for u on youtube")
    search = input("What do u wanna search on youtube: ")
    speak(f"Searching {search} on youtube")
    type(f"Searching {search} on youtube")
    webbrowser.open(f"https://www.youtube.com./search?q={search}")

def open_system_app():
    speak("Which application should i open for u")
    type("Which application should i open for u:")
    app = input(" ")
    speak(f"Opening {app}")
    type(f"Opening {app}...")
    os.system(app)

def take_screenshot():
    speak("Taking screenshot in threee twooo one")
    screenshot = pyautogui.screenshot()

    timestamp = datetime.datetime.now().strftime("%d%m%Y_%H%M%S")
    filename = f"screenshot_{timestamp}.png"

    screenshot.save(filename)

    speak("Screenshot saved successfully")
    type("Screenshot saved successfully")

def current_time():
    current = datetime.datetime.now().strftime("%H:%M:%S")

    speak(f"The time ryt now is {current}")
    type(time)

def text_at_whatsapp():
    print(Fore.RED + Style.BRIGHT + "---- Make sure ur WHATSAPP WEB is logged in ----")
    reset()

    speak("Enter phone number and the message u would like to send")
    phone = int(input("Enter recipents phone no: "))
    text = input("Enter the message u wanna send: ")

    speak(f"texting user")
    pywhatkit.sendwhatmsg_instantly(f"+91{phone}", text)
    speak("Text send successfully")
    type("Text send successfully")

def lock_laptop():
    speak("Locking Device")
    os.system("rundll32.exe user32.dll,LockWorkStation")
    speak("Device Locked")
    print(Fore.GREEN + "Welcome once again")
    reset()


def open_working_setup():
    speak("Opening ur working setup")
    webbrowser.open("https://www.youtube.com")
    webbrowser.open_new_tab("https://www.github.com")
    webbrowser.open_new_tab("https://www.chatgpt.com")
    webbrowser.open_new_tab("https://www.leetcode.com")
    webbrowser.open_new_tab("https://www.notion.com")

    speak("Setup opened. Lock in")

def about_developer():
    pyautogui.press("win")
    time.sleep(1)
    pyautogui.write("notepad", interval = 0.08)
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(1.5)

    pyautogui.write("Heyy there\n\n" \
    "" \
    "Jarvis is python-based command-line assistant developed by Puneet Jha \n" \
    "It provides task automation, System interaction and clean CLI experience \n\n" \
    "" \
    "If u need assistance, JARVIS is always there.... \n" \
    "Hope u enjoy this project \n" , interval = 0.04)
    pyautogui.press("enter")
    pyautogui.press("enter")
    pyautogui.write("-- Puneet Jha")

def surprise_me():
    speak("Dont worry Its completely safe")
    print(Fore.RED + Style.BRIGHT + "---- Dont worry. Its completely SAFE ----")
    reset()

    time.sleep(0.75)
    pyautogui.press("win")
    time.sleep(1)
    pyautogui.write("powershell", interval = 0.08)
    pyautogui.press("enter")
    time.sleep(3)

    pyautogui.hotkey("alt", "enter")
    time.sleep(1)

    pyautogui.write("$Host.UI.RawUI.ForegroundColor = 'Green'", interval=0.05)
    pyautogui.press("enter")
    time.sleep(0.5)

    commands = [
        "whoami",
        "Get-Date",
        "ipconfig",
        "netstat -ano",
        "Get-Process | Sort CPU -Descending | Select -First 10",
        "netsh wlan show profiles",
        "systeminfo"
    ]

    for cmds in commands:
        pyautogui.write(cmds, interval = 0.05)
        pyautogui.press("enter")
        time.sleep(2)

    time.sleep(3)
    pyautogui.hotkey("alt", "f4")

def shutdown_jarvis():
    speak("U are now exiting jarvis")

    print(Fore.BLUE + Style.BRIGHT + "JARVIS")
    speak("status offline")
    print(Fore.GREEN + "Status: ", end = "")
    type(Fore.RED + Style.BRIGHT + "Offline")
    reset()

    speak("Deactivating command line interface")
    print(Fore.RED + Style.BRIGHT + "Mode: ", end = "")
    type(Fore.MAGENTA + Style.BRIGHT + "Disconnecting...")
    reset()

def main():
    running = True

    while(running):
        task = input("\nHow may i assist u today: ").lower()
        reset()

        if task == "help":
            print(Fore.BLACK + "-- Enter command no or type task name --")
            reset()
            print(Fore.WHITE + Style.BRIGHT + "1. Open website\n"
            "2. Search on youtube\n"
            "3. Open system app\n"
            "4. Take screenshot\n"
            "5. Current time\n"
            "6. Text at whatsapp\n"
            "7. Lock device\n"
            "8. Open working setup\n"
            "9. Surprise me\n"
            "10. About developer\n"
            "11. Exit Jarvis")
            reset()

        elif task == "open website" or task == "open web" or task == "1":
            open_website()
        elif task == "search on youtube" or task == "2":
            search_on_youtube()
        elif task == "open system app" or task == "open app" or task == "3":
            open_system_app()
        elif task == "take screenshot" or task == "4":
            take_screenshot()
        elif task == "current time" or task == "5":
            current_time()
        elif task == "text at whatsapp" or task == "whatsapp" or task == "6":
            text_at_whatsapp()
        elif task == "lock device" or task == "lock" or task == "7":
            lock_laptop()
        elif task == "open working setup" or task == "setup" or task == "8":
            open_working_setup()
        elif task == "surprise me" or task == "surprise" or task == "9":
            surprise_me()
        elif task == "about developer" or task == "about dev" or task == "10":
            about_developer()
        elif task == "exit jarvis" or task == "exit" or task == "11":
            shutdown_jarvis()
            running = False
        else:
            speak("Wrong input")
            type(Fore.YELLOW + "Wrong Input.")
            reset()

main()