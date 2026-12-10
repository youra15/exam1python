def cryptic_sorter(strings: list[str]) -> list[str]:
    res = list(strings)
    n = len(res)
    for i in range(n):
        for j in range (n - 1):
            cle_gauche = (len(res[j]), res[j].lower())
            cle_droite = (len(res[j + 1]), res[j + 1].lower())
            if cle_gauche > cle_droite:
                res[j], res[j + 1] = res[j + 1], res[j]
    return res
