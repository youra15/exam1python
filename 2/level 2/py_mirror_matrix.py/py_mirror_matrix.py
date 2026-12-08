def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    res = []
    for rev in matrix:
        res.append(rev[::-1])
    return res
