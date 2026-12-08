def twist_sequence(arr: list[int], k: int) -> list[int]:
    stack = []
    while k > len(arr) and len(arr):
        k -= len(arr)
    pos = len(arr) - k
    for c in arr[pos:]:
        stack.append(c)
    for c in arr[:pos]:
        stack.append(c)
    return stack


if __name__ == "__main__":
    print(twist_sequence([1,2,3,4,5], 2))
    print(twist_sequence([1,2,3], 1))
    print(twist_sequence([1,2,3,4], 0))
    print(twist_sequence([1,2,3], 5))
    print(twist_sequence([], 3))