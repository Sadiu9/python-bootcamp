class Robot:
    def __init__(self, coins = 0, coordinates = None):
        self._coordinates = coordinates if coordinates is not None else [0, 0]
        self._coins = coins

    @property
    def coordinates(self):
        return self._coordinates

    def turn_right(self):
        self._coordinates = [self._coordinates[0], self._coordinates[1]+1]

    def turn_down(self):
        self._coordinates = [self._coordinates[0]+1, self._coordinates[1]]

    @property
    def coins(self):
        return self._coins

    def add_coins(self,field):
        r, c = self._coordinates
        self._coins += field[r][c]

    def choose_step(self, rows, cols, field):
        self.add_coins(field)
        r, c = self._coordinates

        if r == rows - 1 and c == cols - 1:
            return 1

        if r == rows - 1:
            self.turn_right()
        elif c == cols - 1:
            self.turn_down()
        elif field[r + 1][c] > field[r][c + 1]:
            self.turn_down()
        else:
            self.turn_right()

        return None

def start(field, rows, cols):
    r = Robot()
    while r.choose_step(rows, cols, field) != 1:
        r.choose_step(rows, cols, field)
    print(r.coins)

def main():
    rows_and_cols = input().split()
    rows = int(rows_and_cols[0])
    cols = int(rows_and_cols[1])

    field = []

    for _ in range(rows):
        col = input().split()
        arr = []
        for j in col:
            arr.append(int(j))
            if len(col) > cols:
                print ('invalid data')
                return 0
        field.append(arr)

    start(field, rows, cols)


if __name__ == '__main__':
    main()