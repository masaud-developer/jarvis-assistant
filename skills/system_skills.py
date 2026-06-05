import pyautogui
from datetime import datetime


def take_screenshot():
    filename = datetime.now().strftime("screenshot_%Y-%m-%d_%H-%M-%S.png")
    path = f"data/{filename}"

    screenshot = pyautogui.screenshot()
    screenshot.save(path)

    return path