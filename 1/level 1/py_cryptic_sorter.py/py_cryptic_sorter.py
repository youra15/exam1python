def cryptic_sorter(strings: list[str]) -> list[str]:
    result = list(strings)
    n = len(result)
    for i in range(n):
        for j in range(n - 1):
            cle_gauche = (len(result[j]), result[j].lower())
            cle_droite = (len(result[j + 1]), result[j + 1].lower())
            if cle_gauche > cle_droite:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result

if __name__ == "__main__":
    print(cryptic_sorter(["apple","cat","banana","dog","elephant"]))
    print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))
    print(cryptic_sorter(["hello","world","hi","test"]))
    print(cryptic_sorter([]))
    print(cryptic_sorter([""]))
