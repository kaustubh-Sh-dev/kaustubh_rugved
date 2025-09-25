def rotate_matrix(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    
    for i in range(n):
        matrix[i].reverse()
    
    return matrix

def spiral_order(matrix):
    if (not matrix):
        return []
    
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    
    while (top <= bottom and left <= right):
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1
        
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        if (top <= bottom):
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1
        
        if (left <= right):
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    
    return result

n = int(input("Enter matrix size: "))
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

print("Rotated matrix:")
rotated = rotate_matrix(matrix)
for row in rotated:
    print(row)

print("Spiral order:")
spiral = spiral_order(matrix)
print(spiral)
