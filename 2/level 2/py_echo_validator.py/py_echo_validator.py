def echo_validator(text: str) -> bool:
    lettres = [c for c in text.lower() if c.isalpha()]
    if not lettres:
        return False
    else:
        return (lettres == lettres[::-1])
