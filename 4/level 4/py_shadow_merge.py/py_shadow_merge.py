def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    for c in list2:
        list1.append(c)
    return sorted(list1)
