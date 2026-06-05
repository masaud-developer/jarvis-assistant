import webbrowser


def open_google():
    webbrowser.open("https://www.google.com")


def open_youtube():
    webbrowser.open("https://www.youtube.com")


def search_google(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)