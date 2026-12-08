def cryptic_sorter(strings: list[str]) -> list[str]:
    res = list(strings)
    n = (len(res))
    for i in range(n):
        for j in range (n - 1):
            cle_gauche = (len(res[j]), res[j].lower())
            cle_droite = (len(res[j + 1]), res[j + 1].lower())
            if cle_gauche > cle_droite:
                res[j], res[j + 1] = res[j + 1], res[j]
    return res

if __name__ == "__main__":
    print(cryptic_sorter(["apple","cat","banana","dog","elephant"]))
    print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))
    print(cryptic_sorter(["hello","world","hi","test"]))
    print(cryptic_sorter([]))
    print(cryptic_sorter([""]))
