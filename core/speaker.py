import pyttsx3


engine = pyttsx3.init()

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)


def set_voice(voice_index=0):
    voices = engine.getProperty("voices")

    if not voices:
        print("No voices found on this system.")
        return

    if 0 <= voice_index < len(voices):
        engine.setProperty("voice", voices[voice_index].id)
        print(f"Voice selected: {voices[voice_index].name}")
    else:
        print("Invalid voice index. Using default voice.")


# Use 0 for male, try 1 for female
set_voice(0)


def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()