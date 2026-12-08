def string_sculptor(text: str) -> str:
    start = 0
    i = 0
    text = list(text)
    for c in text:
        # if c == ' ':
        #     start = 0
        if not start % 2 and c.isalpha():
            text[i] = c.lower()
            start += 1
        elif c.isalpha():
            text[i] = c.upper()
            start += 1
        i += 1
    return "".join(text)

if __name__ == "__main__":
    print(string_sculptor("hello"))
    print(string_sculptor("Hello World"))
    print(string_sculptor("abc123def"))
    print(string_sculptor("Python3.9!"))
    print(string_sculptor(""))