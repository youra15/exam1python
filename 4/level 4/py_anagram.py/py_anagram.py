def anagram(s1: str, s2: str) -> bool:
    trimed1 = [c.lower() for c in s1 if c.isalpha()]
    trimed2 = [c.lower() for c in s2 if c.isalpha()]
    return sorted(trimed1) == sorted(trimed2)
