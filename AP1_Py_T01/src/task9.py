def derivative(natural, point, reals):
    rez = 0
    for i in range(0, len(reals)-1):
        rez += (reals[i]*natural)*(point**(natural-1))
        natural = natural - 1
    return rez

def main():
    natural_and_point_string = input().split()
    natural_num = int(natural_and_point_string[0])
    point_num = float(natural_and_point_string[1])
    
    real_nums = []
    for i in range(natural_num+1):
        real_nums.append(float(input()))

    rez = derivative(natural_num, point_num, real_nums)
    print(f'{rez:.3f}')


if __name__ == "__main__":
    main()