from datetime import datetime
from skills.calculator_skills import calculate_expression


def handle_command(command):
    command = command.lower().strip()

    if "calculate" in command:
        expression = command.replace("calculate", "").strip()
        result = calculate_expression(expression)

        if result is not None:
            return f"The answer is {result}, boss."
        else:
            return "I could not calculate that, boss."

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The time is {current_time}, boss."

    elif "hello" in command or "hi" in command:
        return "Hello boss, I am ready."

    elif "stop" in command or "exit" in command or "quit" in command:
        return "Stopping Jarvis, boss."

    else:
        return "Sorry boss, I do not know that command yet."