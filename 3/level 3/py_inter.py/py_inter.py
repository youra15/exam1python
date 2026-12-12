def inter(s1: str, s2: str) -> str:
    stack = []
    for c in s1:
        if c in s2 and c not in stack:
            stack.append(c)

    return "".join(stack)
