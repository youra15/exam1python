def string_permutation_checker(s1: str, s2: str) -> bool:
    return sorted(s1) == sorted(s2)


def string_permutation_checker(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False

    counts = {}

    for c in s1:
        counts[c] = counts.get(c, 0) + 1

    for c in s2:
        counts[c] = counts.get(c, 0) - 1

    for val in counts.values():
        if val != 0:
            return False

    return True
