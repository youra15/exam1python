def inter(s1: str, s2: str) -> str:
    stack = []
    for b in s1:
        if b in s2 and b not in stack:
            stack.append(b)

    return "".join(stack)
    