from decorators import remove_spaces


@remove_spaces
def get_greeting(name):
    return f"Привіт, {name}! Як у тебе справи?"


@remove_spaces
def get_text():
    return "  Це   рядок   з   багатьма   пробілами  "


if __name__ == "__main__":
    print(get_greeting("Олена"))
    print(get_text())