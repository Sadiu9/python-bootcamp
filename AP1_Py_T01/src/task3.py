import math
def create_square_matrix(size = 2):
    arr = []
    background = [0]
    for i in range(size):
        line = []
        line.append(0)
        for j in range(size):
            line.append(1)
        line.append(0)
        arr.append(line)

    return arr

def create_circle(radius=2):
    size = 2 * radius if radius % 2 == 0 else 2 * radius + 1
    c = (size - 1) / 2
    return [
        [1 if math.hypot(i - c, j - c) <= radius else 0 for j in range(size)]
        for i in range(size)
    ]

def open_file():
    with open ('/home/sadiu9/Документы/s21/python/AP1_Py_T01_ID_1375362-1/src/input.txt', 'r') as f:
        lines = f.readlines()

    matrix = []
    for i in range(len(lines)):
        l = []
        l.append(0)
        for j in range(len(lines[i])):
            if lines[i][j] != ' ' and lines[i][j] != '\n':
                l.append(int(lines[i][j]))

        l.append(0)
        matrix.append(l)

    return matrix

def find_squares(matrix, square):
    h, w = len(square), len(square[0])
    count = 0
    for i in range(len(matrix) - h + 1):
        for j in range(len(matrix[0]) - w + 1):
            block = [row[j:j+w] for row in matrix[i:i+h]]
            if block == square:
                count += 1
    return count

def main():
    matrix = open_file()
    matrix_rows = len(matrix)
    matrix_columns = len(matrix[0])

    squares = 0
    for i in range(2,matrix_rows):
        square = create_square_matrix(i)
        squares += find_squares(matrix, square)

    circles = 0
    for i in range(1,(matrix_rows//2)-1):
        circle = create_circle(i)
        circles += find_squares(matrix, circle)

    print(squares, circles)

if __name__ == '__main__':
    main()