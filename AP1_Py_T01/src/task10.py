def by_worktime(time, apparats):
    arr = []
    for i in range(len(apparats)-1):
        for j in range(i+1, len(apparats)):
            if apparats[i][2] + apparats[j][2] == time:
                arr.append([apparats[i], apparats[j]])
    return arr

def by_year(apparats):
    arr = []
    for i in range(len(apparats)):
        if apparats[i][0][0] == apparats[i][1][0]:
            arr.append(apparats[i])
    return arr

def ap_sum(apparats):
    arr = []
    for i in range(len(apparats)):
        sum = apparats[i][0][1]+apparats[i][1][1]
        arr.append(sum)
    arr.sort()
    return arr[0]

def main():
    count_and_time_str = input().split()
    if count_and_time_str[0].isdigit() and count_and_time_str[1].isdigit():
        count = int(count_and_time_str[0])
        time = int(count_and_time_str[1])
    else:
        print('Incorrect input')
        return 0

    apparats = []
    for _ in range(count):
        ap_data = input().split()
        for i in range(len(ap_data)):
            if ap_data[i].isdigit():
                ap_data[i] = int(ap_data[i])
            else:
                print('Incorrect input')
                return 0
        apparats.append(ap_data)

    apparats = by_worktime(time, apparats)
    apparats = by_year(apparats)
    print(ap_sum(apparats))


if __name__ == '__main__':
    main()