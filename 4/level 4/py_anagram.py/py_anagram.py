def anagram(s1: str, s2: str) -> bool:
    s1 = s1.lower()
    s2 = s2.lower()
    for c in s1:
        if s1.count(c) != s2.count(c):
            return False
    return True