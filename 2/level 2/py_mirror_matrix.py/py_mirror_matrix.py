def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    res = []
    for c in matrix:
        res.append(c[::-1])
    return res



if __name__ == "__main__":
    print(mirror_matrix([[1, 2, 3], [4, 5, 6]]))
    # Attendu : [[3, 2, 1], [6, 5, 4]]

    print(mirror_matrix([[1, 2], [3, 4], [5, 6]]))
    # Attendu : [[2, 1], [4, 3], [6, 5]]

    print(mirror_matrix([[7]]))
    # Attendu : [[7]]

    print(mirror_matrix([]))
    # Attendu : []

    print(mirror_matrix([[], [1, 2]]))
    # Attendu : [[], [2, 1]]
