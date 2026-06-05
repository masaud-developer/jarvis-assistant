import os
import subprocess
import webbrowser


def open_notepad():
    subprocess.Popen("notepad.exe")


def open_calculator():
    subprocess.Popen("calc.exe")


def open_chrome():
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    ]

    for path in chrome_paths:
        if os.path.exists(path):
            subprocess.Popen(path)
            return True

    webbrowser.open("https://www.google.com")
    return False


def open_vscode():
    possible_paths = [
        os.path.join(os.path.expanduser("~"), r"AppData\Local\Programs\Microsoft VS Code\Code.exe"),
        r"C:\Program Files\Microsoft VS Code\Code.exe"
    ]

    for path in possible_paths:
        if os.path.exists(path):
            subprocess.Popen(path)
            return True

    try:
        subprocess.Popen("code", shell=True)
        return True
    except Exception:
        return False


def open_folder(possible_paths):
    for path in possible_paths:
        if os.path.exists(path):
            os.startfile(path)
            return True

    return False


def open_desktop():
    possible_paths = [
        os.path.join(os.path.expanduser("~"), "Desktop"),
        os.path.join(os.path.expanduser("~"), "OneDrive", "Desktop"),
        r"C:\Users\a2z\OneDrive\Desktop"
    ]

    return open_folder(possible_paths)


def open_downloads():
    possible_paths = [
        os.path.join(os.path.expanduser("~"), "Downloads"),
        os.path.join(os.path.expanduser("~"), "OneDrive", "Downloads"),
        r"C:\Users\a2z\Downloads"
    ]

    return open_folder(possible_paths)


def open_documents():
    possible_paths = [
        os.path.join(os.path.expanduser("~"), "Documents"),
        os.path.join(os.path.expanduser("~"), "OneDrive", "Documents"),
        r"C:\Users\a2z\OneDrive\Documents"
    ]

    return open_folder(possible_paths)