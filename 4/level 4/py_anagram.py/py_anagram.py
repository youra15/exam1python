def anagram(s1: str, s2: str) -> bool:
    trimed1 = [c.lower() for c in s1 if c.isalpha()]
    trimed2 = [c.lower() for c in s2 if c.isalpha()]
    return sorted(trimed1) == sorted(trimed2)

def anagram(s1: str, s2: str) -> bool:
    counts = {}

    for c in s1.lower():
        if c != " ":
            counts[c] = counts.get(c, 0) + 1

    for c in s2.lower():
        if c != " ":
            counts[c] = counts.get(c, 0) - 1

    for val in counts.values():
        if val != 0:
            return False

    return True
