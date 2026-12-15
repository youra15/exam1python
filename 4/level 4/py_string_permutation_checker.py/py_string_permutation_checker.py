def string_permutation_checker(s1: str, s2: str) -> bool:
    for c in s1 + s2:
        if s1.count(c) != s2.count(c):
            return False
    return True
