def string_sculptor(text: str) -> str:
    start = 0
    i = 0
    text = list(text)
    for c in text:
        if not start % 2 and c.isalpha():
            text[i] = c.lower()
            start += 1
        elif c.isalpha():
            text[i] = c.upper()
            start += 1
        i += 1
    return "".join(text)
