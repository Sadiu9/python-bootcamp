def seporate_str(string: str):
    return string.split()

def main():
    first_str = seporate_str(input())
    second_str = seporate_str(input())

    rez = 0
    for i in range(len(first_str)):
        rez+=float(first_str[i])*float(second_str[i])

    print (rez)


if __name__ == '__main__':
    main()