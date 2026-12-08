def cryptic_sorter(strings: list[str]) -> list[str]:
    result = list(strings)  # copie, pour ne pas modifier l'original

    for i in range(1, len(result)):
        tmp = result[i]
        cle = (len(tmp), tmp.lower())

        j = i - 1
        # on décale vers la droite tous les éléments plus "grands"
        while j >= 0 and (len(result[j]), result[j].lower()) > cle:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = tmp # on insère à la bonne place

    return result


if __name__ == "__main__":
    print(cryptic_sorter(["apple","cat","banana","dog","elephant"]))
    print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))
    print(cryptic_sorter(["hello","world","hi","test"]))
    print(cryptic_sorter([]))
    print(cryptic_sorter([""]))