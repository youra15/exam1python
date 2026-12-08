def inter(s1: str, s2: str) -> str:
    stock = []
    for b in s1:
        if b in s2 and b not in stock:
            stock.append(b)

    return "".join(stock)

if __name__ == "__main__":
    print(inter("hello", "world"))
    print(inter("banana", "band"))
    print(inter("abcabc", "bc"))
    print(inter("abc", "xyz"))
    print(inter("", "abc"))