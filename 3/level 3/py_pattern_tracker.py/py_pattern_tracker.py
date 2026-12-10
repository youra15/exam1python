def pattern_tracker(text: str) -> int:
    count = 0
    for i in range(len(text) - 1):
        if text[i:i + 2] in "0123456789":
            count += 1
    return count
