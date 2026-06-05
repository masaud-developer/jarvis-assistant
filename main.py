from core.listener import listen
from core.speaker import speak
from core.command_handler import handle_command


def main():
    speak("Jarvis system started. Say Jarvis before your command.")

    wake_words = [
        "jarvis",
        "jervis",
        "service",
        "jab is",
        "javis",
        "travis"
    ]

    while True:
        command = listen()

        if not command:
            continue

        if any(wake in command for wake in wake_words):
            for wake in wake_words:
                command = command.replace(wake, "")

            command = command.strip()

            if command == "":
                speak("Yes boss")
                continue

            response = handle_command(command)

            if response:
                speak(response)

            if "stop" in command or "exit" in command or "quit" in command:
                speak("Goodbye boss.")
                break

        else:
            print("Wake word not detected.")


if __name__ == "__main__":
    main()