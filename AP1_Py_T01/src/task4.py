def main():
    row_cnt = input()
    if row_cnt.isdigit():
        row_cnt = int(row_cnt)
    else:
        print('Natural number was expected')
        return 0
    
    print(1)
    prev_nums = [1]
    for i in range(row_cnt-1):
        first_prev_idx = -1
        scnd_prev_idx = 0
        new_nums = []
        for i in range(len(prev_nums)+1):
            if first_prev_idx < 0:
                new_nums.append(prev_nums[scnd_prev_idx])
            elif scnd_prev_idx > len(prev_nums)-1:
                new_nums.append(prev_nums[first_prev_idx])
            else:
                new_nums.append(prev_nums[first_prev_idx] + prev_nums[scnd_prev_idx])
            first_prev_idx += 1
            scnd_prev_idx += 1
        print(*new_nums)
        prev_nums = new_nums

if __name__ == '__main__':
    main()