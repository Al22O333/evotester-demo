"""Demo module for the live run: simple string helpers."""


def normalize(text):
    return text.strip().lower()


def repeat(text, times):
    if times < 0:
        raise ValueError("times must be non-negative")
    return text * times


def first_word(text):
    words = text.split()
    if not words:
        raise ValueError("text has no words")
    return words[0]