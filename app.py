import customtkinter as ctk
import threading

from core.listener import listen, setup_microphone
from core.speaker import speak
from core.command_handler import handle_command


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class JarvisApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Jarvis Assistant")
        self.geometry("900x600")
        self.resizable(False, False)

        self.is_listening = False
        setup_microphone()

        self.build_ui()

    def build_ui(self):
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        self.logo_label = ctk.CTkLabel(
            self.sidebar,
            text="JARVIS",
            font=("Arial", 30, "bold")
        )
        self.logo_label.pack(pady=(30, 10))

        self.status_label = ctk.CTkLabel(
            self.sidebar,
            text="Status: Idle",
            font=("Arial", 14)
        )
        self.status_label.pack(pady=10)

        self.start_button = ctk.CTkButton(
            self.sidebar,
            text="Start Listening",
            height=45,
            command=self.start_listening_thread
        )
        self.start_button.pack(pady=20, padx=20, fill="x")

        self.stop_button = ctk.CTkButton(
            self.sidebar,
            text="Stop",
            height=45,
            fg_color="#8B0000",
            hover_color="#B22222",
            command=self.stop_listening
        )
        self.stop_button.pack(pady=10, padx=20, fill="x")

        self.clear_button = ctk.CTkButton(
            self.sidebar,
            text="Clear Console",
            height=40,
            command=self.clear_console
        )
        self.clear_button.pack(pady=10, padx=20, fill="x")

        self.main_area = ctk.CTkFrame(self, corner_radius=20)
        self.main_area.pack(side="right", expand=True, fill="both", padx=20, pady=20)

        self.title_label = ctk.CTkLabel(
            self.main_area,
            text="AI Voice Assistant Dashboard",
            font=("Arial", 28, "bold")
        )
        self.title_label.pack(pady=(30, 10))

        self.subtitle_label = ctk.CTkLabel(
            self.main_area,
            text="Say: Jarvis calculate 25 plus 10",
            font=("Arial", 15),
            text_color="gray"
        )
        self.subtitle_label.pack(pady=5)

        self.console = ctk.CTkTextbox(
            self.main_area,
            width=620,
            height=330,
            font=("Consolas", 14)
        )
        self.console.pack(pady=25)

        self.manual_input = ctk.CTkEntry(
            self.main_area,
            width=500,
            height=45,
            placeholder_text="Type a command manually..."
        )
        self.manual_input.pack(pady=5)

        self.send_button = ctk.CTkButton(
            self.main_area,
            text="Run Command",
            height=40,
            command=self.run_manual_command
        )
        self.send_button.pack(pady=10)

        self.log("Jarvis app started.")
        self.log("Click Start Listening or type a command manually.")

    def log(self, message):
    self.after(0, self._safe_log, message)


    def _safe_log(self, message):
        self.console.insert("end", message + "\n")
        self.console.see("end")

    def start_listening_thread(self):
        if self.is_listening:
            self.log("Already listening...")
            return

        self.is_listening = True
        self.status_label.configure(text="Status: Listening")
        self.log("Listening started...")

        thread = threading.Thread(target=self.listen_loop, daemon=True)
        thread.start()

    def listen_loop(self):
        wake_words = [
            "jarvis",
            "jervis",
            "service",
            "jab is",
            "javis",
            "travis"
        ]

        while self.is_listening:
            command = listen()

            if not command:
                self.log("No clear command detected.")
                continue

            self.log(f"You said: {command}")

            if any(wake in command for wake in wake_words):
                for wake in wake_words:
                    command = command.replace(wake, "")

                command = command.strip()

                if command:
                    self.log(f"Running: {command}")
                    response = handle_command(command)

                    if response:
                        self.log(f"Jarvis: {response}")
                else:
                    speak("Yes boss")
                    self.log("Jarvis: Yes boss")
            else:
                self.log("Wake word not detected.")

    def stop_listening(self):
        self.is_listening = False
        self.status_label.configure(text="Status: Idle")
        self.log("Listening stopped.")

    def run_manual_command(self):
        command = self.manual_input.get().strip().lower()

        if not command:
            self.log("Please type a command first.")
            return

        self.log(f"Manual command: {command}")

        response = handle_command(command)

        if response:
            self.log(f"Jarvis: {response}")

        self.manual_input.delete(0, "end")

    def clear_console(self):
        self.console.delete("1.0", "end")


if __name__ == "__main__":
    app = JarvisApp()
    app.mainloop()