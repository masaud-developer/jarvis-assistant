import json
import os


MEMORY_FILE = "data/memory.json"


def normalize_text(text):
    return text.lower().strip().replace("favourite", "favorite")


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {
            "facts": {},
            "learned_commands": {}
        }

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            memory = json.load(file)

        if "facts" not in memory:
            old_memory = memory
            memory = {
                "facts": old_memory,
                "learned_commands": {}
            }

        if "learned_commands" not in memory:
            memory["learned_commands"] = {}

        return memory

    except json.JSONDecodeError:
        return {
            "facts": {},
            "learned_commands": {}
        }


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)


def remember_fact(key, value):
    memory = load_memory()
    memory["facts"][key] = value
    save_memory(memory)


def get_fact(key):
    memory = load_memory()
    return memory["facts"].get(key)


def learn_command(command, response):
    memory = load_memory()
    command = normalize_text(command)
    memory["learned_commands"][command] = response
    save_memory(memory)


def get_learned_response(command):
    memory = load_memory()
    command = normalize_text(command)
    learned_commands = memory.get("learned_commands", {})

    if command in learned_commands:
        return learned_commands[command]

    for saved_command, response in learned_commands.items():
        saved_command = normalize_text(saved_command)

        if saved_command in command or command in saved_command:
            return response

    return None


def get_all_memory():
    return load_memory()


def clear_learned_commands():
    memory = load_memory()
    memory["learned_commands"] = {}
    save_memory(memory)