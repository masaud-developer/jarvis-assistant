import speech_recognition as sr


recognizer = sr.Recognizer()
microphone = sr.Microphone()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.6
recognizer.phrase_threshold = 0.2
recognizer.non_speaking_duration = 0.3


def setup_microphone():
    """
    Calibrate microphone only once when app starts.
    Do not calibrate before every command.
    """
    with microphone as source:
        print("Calibrating microphone...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Microphone ready.")


def listen():
    try:
        with microphone as source:
            print("Listening...")
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        try:
            command = recognizer.recognize_google(audio, language="en-IN")
            command = command.lower().strip()
            print(f"You said: {command}")
            return command

        except sr.UnknownValueError:
            print("Could not understand audio.")
            return ""

        except sr.RequestError:
            print("Speech recognition service failed.")
            return ""

    except sr.WaitTimeoutError:
        print("No voice detected.")
        return ""

    except Exception as e:
        print(f"Microphone error: {e}")
        return ""