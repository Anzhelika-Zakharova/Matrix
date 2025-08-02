matrix = [
    [1,2,3],
    [3,4,5],
    [5,6,7]
]
def sum_of_diagonal(matrix):
    sum_of_el = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if i == j:
                sum_of_el += matrix[i][j]
    print(sum_of_el)

sum_of_diagonal(matrix)

def transpose(matrix):
    tMatrix = [
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            tMatrix[i][j] = matrix[j][i]
    print(tMatrix)

transpose(matrix)


