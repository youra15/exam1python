def anagram(s1: str, s2: str) -> bool:
    trimed1 = [c.lower() for c in s1 if c.isalpha()]
    trimed2 = [c.lower() for c in s2 if c.isalpha()]
    return sorted(trimed1) == sorted(trimed2)

if __name__ == "__main__":
    print(anagram("listen", "silent"))
    print(anagram("Triangle", "Integral"))
    print(anagram("Dormitory", "Dirty Room"))
    print(anagram("hello", "world"))
    print(anagram("", ""))
    print(anagram("abc", "abcc"))