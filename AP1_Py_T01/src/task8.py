def main():
    count = int(input())
    arr = []
    for i in range(count):
        num = int(input())
        if not (num in arr):
            arr.append(num)

    print('\n\n')
    print(len(arr))


if __name__ == '__main__':
    main()