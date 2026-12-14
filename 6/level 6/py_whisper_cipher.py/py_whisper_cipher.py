def whisper_cipher(text: str, shift: int) -> str:
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    res = ""

    for c in text:
        if c in lower:
            res += lower[(lower.index(c) + shift) % 26]
        elif c in upper:
            res += upper[(upper.index(c) + shift) % 26]
        else:
            res += c

    return res
