def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    result = []
    for rev in matrix:
        result.append(rev[::-1])
    return result